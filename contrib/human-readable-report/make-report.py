#!/usr/bin/env python3
"""Check a TRO's signature, then render the human-readable report with it.

Run from the top level of the archive, e.g.

    python make-report.py tro/<name>.jsonld -o REPORT.md \
        --trs-key-wkd <ADDRESS> --fingerprint <FINGERPRINT-PUBLISHED-BY-TRS>

Steps:
 1. obtains the TRS's public key from where the TRS publishes it, with one of
    --trs-key-wkd (Web Key Directory), --trs-key-server (key server, needs
    --fingerprint) or --trs-key-url (a key file), then runs
    `tro-utils verify-signature` against it and records the exact commands,
    their output and exit status, and where the key was found. Without these,
    --keyring, --gnupghome or --trs-keys are passed through, and failing all
    of them the key embedded in the TRO is used (--use-embedded-key);
 2. renders human-readable-report.jinja2 with `tro-utils report`, the result
    of step 1 being made available to the template as `verification`.

tro-utils passes only the TRO to a template, so the result is prepended to a
temporary copy of the template as a `{% set verification = ... %}` literal.
The template also works without this script; it then just says the signature
was not checked.

Requires tro-utils (and Graphviz `dot`, which `tro-utils report` needs).
"""
import argparse
import hashlib
import datetime
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def jinja_literal(v):
    """A Jinja expression evaluating to v (dict/list/str/int/float/bool/None)."""
    if v is None:
        return "none"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        # Python-style escapes, ASCII only: Jinja unescapes string literals
        # the same way Python does.
        return json.dumps(v, ensure_ascii=True)
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(jinja_literal(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join(
            f"{jinja_literal(str(k))}: {jinja_literal(x)}" for k, x in v.items()
        ) + "}"
    raise TypeError(type(v))


def wkd_urls(address):
    """The Web Key Directory URLs (advanced, then direct method) for an address."""
    local, domain = address.rsplit("@", 1)
    domain = domain.lower()
    digest = hashlib.sha1(local.lower().encode()).digest()
    alphabet = "ybndrfg8ejkmcpqxot1uwisza345h769"   # z-base-32
    bits = "".join(f"{b:08b}" for b in digest)
    zb = "".join(alphabet[int(bits[i:i + 5].ljust(5, "0"), 2)] for i in range(0, len(bits), 5))
    q = "?l=" + urllib.request.quote(local)
    return [f"https://openpgpkey.{domain}/.well-known/openpgpkey/{domain}/hu/{zb}{q}",
            f"https://{domain}/.well-known/openpgpkey/hu/{zb}{q}"]


def wkd_fetch(address):
    """Fetch a key by WKD without GnuPG's dirmngr; returns (bytes, url) or (None, error)."""
    errors = []
    for url in wkd_urls(address):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return r.read(), url
        except Exception as e:   # noqa: BLE001 - report any failure
            errors.append(f"{url}: {e}")
    return None, "; ".join(errors)


def tro_utils_version(exe):
    try:
        out = subprocess.run([exe, "--version"], capture_output=True, text=True)
        return out.stdout.strip().split()[-1] if out.returncode == 0 else ""
    except OSError:
        return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("declaration", help="path to the TRO .jsonld, as a reader would type it")
    ap.add_argument("-o", "--output", default="REPORT.md")
    ap.add_argument("-t", "--template", default=os.path.join(HERE, "human-readable-report.jinja2"))
    ap.add_argument("--tro-utils", default=shutil.which("tro-utils") or "tro-utils",
                    help="tro-utils executable")
    g = ap.add_argument_group("passed to tro-utils verify-signature")
    g.add_argument("--keyring")
    g.add_argument("--gnupghome")
    g.add_argument("--trs-keys")
    g.add_argument("--fingerprint", action="append", default=[])
    g.add_argument("--trs-key-wkd", metavar="ADDRESS",
                   help="e-mail address under which the TRS publishes its key in a Web Key "
                        "Directory; fetched into a temporary GnuPG home")
    g.add_argument("--trs-key-server", metavar="SERVER",
                   help="key server where the TRS publishes its key (e.g. hkps://keys.openpgp.org); "
                        "the key is fetched by the --fingerprint given")
    g.add_argument("--trs-key-url", metavar="URL",
                   help="URL of a key file the TRS publishes; downloaded and used as --keyring")
    a = ap.parse_args()
    sources = [x for x in (a.trs_key_wkd, a.trs_key_server, a.trs_key_url) if x]
    if len(sources) > 1:
        ap.error("give only one of --trs-key-wkd, --trs-key-server, --trs-key-url")
    if sources and (a.keyring or a.gnupghome):
        ap.error("--trs-key-* cannot be combined with --keyring or --gnupghome")
    if a.trs_key_server and not a.fingerprint:
        ap.error("--trs-key-server needs --fingerprint")

    # 1. obtain the key, then verify the signature
    shown = []   # the commands as a reader would type them
    notes = []   # anything the reader should know about how the key was obtained
    keydir = tempfile.mkdtemp()
    os.chmod(keydir, 0o700)
    key_file = ""
    key_source = ""
    cmd = ["tro-utils", "verify-signature"]
    run = None
    actual_home = []

    def failed(what, proc_or_msg):
        msg = proc_or_msg if isinstance(proc_or_msg, str) else proc_or_msg.stderr
        return subprocess.CompletedProcess([], 1, "", f"could not obtain the TRS key {what}: {msg}")

    if a.trs_key_wkd:
        key_source = f"obtained through the TRS's Web Key Directory (WKD), for `{a.trs_key_wkd}`"
        locate = ["gpg", "--auto-key-locate", "clear,nodefault,wkd", "--locate-keys", a.trs_key_wkd]
        shown.append(shlex.join(locate))
        lk = subprocess.run(["gpg", "--batch", "--homedir", keydir] + locate[1:],
                            capture_output=True, text=True)
        if lk.returncode != 0:
            # GnuPG's own fetcher (dirmngr) can be blocked where plain HTTPS is not:
            # fetch the same WKD URL directly and import it.
            data, where = wkd_fetch(a.trs_key_wkd)
            if data is None:
                run = failed("through WKD", lk.stderr.strip() + "; " + where)
            else:
                imp = subprocess.run(["gpg", "--batch", "--homedir", keydir, "--import"],
                                     input=data, capture_output=True)
                if imp.returncode != 0:
                    run = failed("through WKD", imp.stderr.decode(errors="replace"))
                notes.append(f"GnuPG's own WKD lookup failed here; the key was fetched from the "
                             f"same WKD URL directly: {where.split('?')[0]}")
        actual_home = ["--gnupghome", keydir]
    elif a.trs_key_server:
        key_source = f"obtained from the key server `{a.trs_key_server}`"
        recv = ["gpg", "--keyserver", a.trs_key_server, "--recv-keys"] + a.fingerprint
        shown.append(shlex.join(recv))
        rk = subprocess.run(["gpg", "--batch", "--homedir", keydir] + recv[1:],
                            capture_output=True, text=True)
        if rk.returncode != 0:
            run = failed("from the key server", rk)
        actual_home = ["--gnupghome", keydir]
    elif a.trs_key_url:
        key_source = f"downloaded from <{a.trs_key_url}>"
        key_file = a.trs_key_url.rstrip("/").split("/")[-1] or "TRS-public-key.asc"
        shown.append(shlex.join(["curl", "-fsSO", a.trs_key_url]))
        dl = subprocess.run(["curl", "-fsS", "-o", os.path.join(keydir, key_file), a.trs_key_url],
                            capture_output=True, text=True)
        if dl.returncode != 0:
            run = failed("by download", dl)
        cmd += ["--keyring", key_file]
    elif a.keyring:
        key_source = f"taken from the keyring file `{a.keyring}`"
    elif a.gnupghome:
        key_source = "taken from a local GnuPG keyring"
    elif a.trs_keys:
        key_source = f"taken from the TRS keys file `{a.trs_keys}`"
    else:
        key_source = "embedded in the TRO itself"
        cmd.append("--use-embedded-key")
    for opt in ("keyring", "gnupghome", "trs_keys"):
        if getattr(a, opt):
            cmd += ["--" + opt.replace("_", "-"), getattr(a, opt)]
    for fp in a.fingerprint:
        cmd += ["--fingerprint", fp]
    cmd.append(a.declaration)
    shown.append(shlex.join(cmd))
    if run is None:
        actual = [os.path.join(keydir, x) if a.trs_key_url and x == key_file else x for x in cmd[1:]]
        if actual_home:
            actual = actual[:1] + actual_home + actual[1:]   # the key fetched above
        run = subprocess.run([a.tro_utils] + actual, capture_output=True, text=True)
    subprocess.run(["gpgconf", "--homedir", keydir, "--kill", "all"], capture_output=True)
    shutil.rmtree(keydir, ignore_errors=True)
    proc = run
    # show paths as the reader's commands have them, not the temporary download
    output = "\n".join(notes + [(proc.stdout + proc.stderr).replace(keydir + os.sep, "").strip()])
    verification = {
        "command": "\n".join(shown),
        "output": output,
        "exit_code": proc.returncode,
        "ok": proc.returncode == 0,
        "key_source": key_source,
        "key_wkd": a.trs_key_wkd or "",
        "key_server": a.trs_key_server or "",
        "key_url": a.trs_key_url or "",
        "key_file": key_file,
        "fingerprints": a.fingerprint,
        "embedded_key": "--use-embedded-key" in cmd,
        "fingerprint_pinned": bool(a.fingerprint),
        "checked_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "tro_utils_version": tro_utils_version(a.tro_utils),
        "declaration": a.declaration,
        # the template by its file name only, not where it sits on this machine
        "generated_with": shlex.join(["python", os.path.basename(sys.argv[0])] + [
            os.path.basename(x) if x == a.template else x for x in sys.argv[1:]]),
    }
    print(f"signature check: {'OK' if verification['ok'] else 'FAILED'} ({verification['command']})",
          file=sys.stderr)

    # 2. render, with the result prepended to a copy of the template
    with open(a.template, encoding="utf-8") as fh:
        body = fh.read()
    with tempfile.NamedTemporaryFile("w", suffix=".jinja2", delete=False, encoding="utf-8") as tmp:
        tmp.write("{%- set verification = " + jinja_literal(verification) + " -%}\n" + body)
    try:
        r = subprocess.run([a.tro_utils, "--declaration", a.declaration, "report",
                            "--template", tmp.name, "--output", a.output])
    finally:
        os.unlink(tmp.name)
    if r.returncode != 0:
        sys.exit(r.returncode)
    # A failed signature check still produces a report (it says so), but the
    # exit status tells a pipeline that something is wrong.
    sys.exit(0 if verification["ok"] else 2)


if __name__ == "__main__":
    main()
