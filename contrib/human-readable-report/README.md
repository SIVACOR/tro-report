# Human-readable TRO report template

`human-readable-report.jinja2` is a self-contained template for `tro-utils report`
(developed against tro-utils 0.5.4, checked with 0.6.1; uses only the context tro-utils already passes in).
It is generic: it reads a TRO only through the TRACE vocabulary (`trov:`, `schema:`) and makes no
assumptions about any particular Trusted Research System (TRS).

    tro-utils --declaration tro/<name>.jsonld report \
        --template human-readable-report.jinja2 --output REPORT.md

There are two templates:

- `human-readable-report.jinja2`: pure TRACE. Reads only `trov:` and `schema:` fields; works for
  any TRS.
- `human-readable-report-sivacor.jinja2`: the same report, plus what the TRO records in the
  [SIVACOR vocabulary](https://vocabulary.sivacor.org/0.1/) (`sivacor:` fields): per step the
  command, container image and digest, host system, resources used, and container settings
  (read-only system files, user, memory cap, network setting, mounts), all marked ‡. Nothing in
  it comes from outside the TRO; environment variables and host paths in the run settings are
  never shown, since they can name licence servers and internal machines.

To also check the TRO's signature first and record the result in the report, use the pre-step
script:

    python make-report.py tro/<name>.jsonld -o REPORT.md \
        --trs-key-wkd <ADDRESS> --fingerprint <FINGERPRINT-PUBLISHED-BY-TRS>

The key is obtained from where the TRS publishes it, with one of `--trs-key-wkd <ADDRESS>`
(Web Key Directory), `--trs-key-server <SERVER>` (key server; needs `--fingerprint`) or
`--trs-key-url <URL>` (a key file). `--keyring`, `--gnupghome` and `--trs-keys` are passed through
instead; with none of these, the key embedded in the TRO is used (which shows the TRO is intact,
not who signed it). If GnuPG's own WKD lookup is blocked (some proxies refuse it), the script
fetches the same WKD URL directly and says so in the recorded output.
It then runs `tro-utils verify-signature` and `tro-utils report`, with the result (commands,
output, exit status, where the key was found) available to the template as `verification`.
It exits 2 if the signature check fails; the report is still written and says so.
The signature covers the exact bytes of the `.jsonld`, so the check needs the original file
(a copy re-saved or extracted as text, even with an extra trailing newline, will fail).

`example/tro/` holds a sample TRO (declaration, signature and timestamp) from one SIVACOR run
(an R step and the pruning step). `example/REPORT-aearep-10349.md` (pure TRACE) and
`example/REPORT-aearep-10349-sivacor-vocab.md` (with the SIVACOR vocabulary) were made from it,
in `example/`, with:

    python ../make-report.py tro/tro-6ace1f5f94d09ede0a87cf07.jsonld \
        -t ../human-readable-report.jinja2 -o REPORT-aearep-10349.md \
        --trs-key-wkd admin@sivacor.org --fingerprint F7DB48539F207AD4612DC408D8BB2071862AFF4A

(and the same with `-t ../human-readable-report-sivacor.jinja2`). `make-report.py -t <template>`
chooses the template.
Requires Graphviz `dot` (tro-utils draws the workflow diagram even though this template does not use it).

Sections: at a glance (steps, durations, signature, internet isolation) · 1. system description
(TRS, its own scalar fields, declared capabilities) · 2. contents of the submitted package ·
3. workflow steps: when each ran, input/output arrangements (numbered as in the TRO), TRS
attestations (a declared capability not attested for a step is shown as not enforced), file changes ·
4. summary analysis (final vs. submitted) · how to verify (signature check result and where the key
was found, composition fingerprint, pointer to the tro-utils docs, collapsed generic commands).
Status is shown by colour square + symbol + word (colour-blind safe).

Notes on the data used:
- Everything comes from the TRO. Fields in a system's own vocabulary are not interpreted: the
  TRS's scalar fields are listed as recorded (marked ‡), and for each step only their number is
  given, since they may hold host names or licence details.
- Internet isolation is reported per step from `trov:hasPerformanceAttribute` (which capability
  warrants it).
- File types come from `trov:mimeType`. tro-utils substitutes `application/octet-stream` when a
  TRO has none, so types are shown only if some artifact has a real type; values that are tool
  errors (e.g. `application/x-decompression-error-...`) show as "unknown". Types that cannot tell
  code from data (plain text, binary, unknown) are glossed with "possibly …" and listed by file
  extension in a collapsed table.
- Times are shown as recorded; where the TRO gives no time zone, none is shown.
