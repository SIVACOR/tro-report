# TRACE report: immediate-beaker

*A human-readable account of what a TRACE system recorded about a computation, derived from the signed, machine-readable TRO. See [How to verify](#how-to-verify-this-archive) at the end.*

**Legend.** Status of a file relative to the arrangement before it:
🟦 ＋ added &nbsp;·&nbsp;
🟧 ≠ changed (same path, different content) &nbsp;·&nbsp;
🟥 ✕ removed (shown as a struck-through gap) &nbsp;·&nbsp;
⬜ = unchanged.
Colour is always paired with a symbol and a word.
‡ marks information recorded in the TRO in the [SIVACOR vocabulary](https://vocabulary.sivacor.org/0.1/) (`sivacor:` fields), not in the TRACE vocabulary.
Arrangements are numbered as in the TRO (`arrangement/0`, `arrangement/1`, …).

## At a glance

- **3 workflow steps**, from 2026-09-16 18:47:42 to 2026-09-16 19:48:55 (61 min 14 s).
- **Files:** 57 in the submitted package, 113 at the end.
- **Signature:** ✓ valid, checked against the TRS's public key obtained through the TRS's Web Key Directory (WKD), for `admin@sivacor.org`, whose fingerprint matches the one given (checked 2026-12-13 18:47 UTC; see [How to verify](#how-to-verify-this-archive)).
- **Step 1** (“SIVACOR workflow execution (00_main.R) step 1”, container `rocker/tidyverse:4.3.1` ‡): 42.5 s; ⚠️ internet isolation not attested, so not enforced; **network access was enabled** ‡.
- **Step 2** (“SIVACOR workflow execution (00_main.do) step 2”, container `dataeditors/stata18-mp:2026-06-02` ‡): 60 min 29 s; ⚠️ internet isolation not attested, so not enforced; **network access was enabled** ‡.
- **Step 3** (“SIVACOR Workspace pruning step”): under 0.1 s; internet isolation not attested, so not enforced.

> ⚠️ **Note on internet access.** This system *can* cut steps off from the internet (see section 1), but it did not attest doing so for any step. Absent that attestation, isolation was not enforced. Results may depend on material downloaded during the run (for example software packages) that is not part of this archive.

## 1. System description

The computation was run and recorded by a [*Trusted Research System*](https://transparency-certified.github.io/trace-specification/docs/tro-declaration-format#trs-description-trov-wasassembledby) (TRS), the party that vouches for what happened.

- **System:** sivacor
- **Description:** SIVACOR AEA Infrastructure
- **Owner:** SIVACOR Team
- **Contact:** admin@sivacor.org
- **URL:** https://sivacor.org/
- **Profile:** SIVACOR TRO profile
- **stackVersion** ‡ (`sivacor:stackVersion`): 0.1.3
- **Signing key:** included in the TRO (see [How to verify](#how-to-verify-this-archive))
- **TRO declared by:** SIVACOR/tro_utils, on 2026-09-16 18:47:41 (with tro-utils 0.4.6)
- **TRACE vocabulary version:** 0.1
- **Description of this TRO:** SIVACOR Run

**Declared capabilities** (TRACE vocabulary, as encoded in the TRO). These are what the system can do; what it applied to each step is listed under that step in section 3.

- `CanIsolateEnvironment`: Runs each step in an isolated environment

- `CanProvideInternetIsolation`: Can cut the step off from the internet

- `CanPreventAuthorIntervention`: Prevents the author from intervening while a step runs

- `CanEnforceCapabilitiesTechnically`: Enforces the above by technical means, not by policy


## 2. Contents of the submitted package

**Arrangement 0** “Before executing workflow” held **57 files**
(57 distinct content hashes).

**File types** (inferred from the MIME type recorded for each file in the TRO): 41 plain text (possibly code, logs or data), 7 binary (possibly data), 5 LaTeX, 2 unknown (type not recorded correctly), 2 CSV.

<details>
<summary>Files of ambiguous type, by extension (50)</summary>

| Extension — recorded type | Files |
| ------------------------- | ----: |
| `(no extension)` — plain text | 3 |
| `.do` — plain text | 35 |
| `.docx` — unknown | 1 |
| `.dta` — binary | 7 |
| `.r` — plain text | 2 |
| `.txt` — plain text | 1 |
| `.xlsx` — unknown | 1 |

</details>


<details>
<summary>Complete file list of arrangement 0 “Before executing workflow” (57 files)</summary>

| Status | File | Type | Hash (first 12) |
| :----: | ---- | ---- | --------------- |
| · | `Replication Brandon et al/.sivacorignore` | plain text | `1741a280ed1e` |
| · | `Replication Brandon et al/code/.Rhistory` | plain text | `06b6a4a3b5ea` |
| · | `Replication Brandon et al/code/00_main.do` | plain text | `fb1c876479eb` |
| · | `Replication Brandon et al/code/00_main.R` | plain text | `b3901d745bbd` |
| · | `Replication Brandon et al/code/any_response.do` | plain text | `a13cc8f83ba5` |
| · | `Replication Brandon et al/code/balance_table_full.do` | plain text | `6e77e9408860` |
| · | `Replication Brandon et al/code/balance_table_race.do` | plain text | `df0e1f46e8ae` |
| · | `Replication Brandon et al/code/callback_byraceged.do` | plain text | `bfc08bf478d2` |
| · | `Replication Brandon et al/code/callback_byraceged_bars.do` | plain text | `8dabdb543834` |
| · | `Replication Brandon et al/code/callback_date.do` | plain text | `b7d54e5dc474` |
| · | `Replication Brandon et al/code/cleanfor_byraceged.do` | plain text | `369ec0c4dc84` |
| · | `Replication Brandon et al/code/composition_robustness.do` | LaTeX | `010fdba5119e` |
| · | `Replication Brandon et al/code/config.do` | plain text | `7f5da82e03ed` |
| · | `Replication Brandon et al/code/event_study_pre.do` | plain text | `b4ce86d14239` |
| · | `Replication Brandon et al/code/figure2.do` | plain text | `5b9d75bd2064` |
| · | `Replication Brandon et al/code/figure3.do` | plain text | `12f17d00b374` |
| · | `Replication Brandon et al/code/figure4.do` | plain text | `5c18881fd4b8` |
| · | `Replication Brandon et al/code/figure5.do` | plain text | `d67f1c1302c6` |
| · | `Replication Brandon et al/code/figure6.do` | plain text | `f1d84ec970a3` |
| · | `Replication Brandon et al/code/figure7a.do` | plain text | `5c10fa045870` |
| · | `Replication Brandon et al/code/figure7b.do` | plain text | `4292a686a419` |
| · | `Replication Brandon et al/code/figure8.do` | plain text | `585ae606ca47` |
| · | `Replication Brandon et al/code/figureI4.do` | plain text | `209658dc8dbb` |
| · | `Replication Brandon et al/code/gen_speccurve_main.do` | plain text | `7e4d5d9eeecb` |
| · | `Replication Brandon et al/code/gen_speccurve_posteffect.do` | plain text | `91208df552b0` |
| · | `Replication Brandon et al/code/main_results_KSIL.do` | plain text | `690bed5f69ff` |
| · | `Replication Brandon et al/code/main_results_proportion.do` | plain text | `eb3e726e46dc` |
| · | `Replication Brandon et al/code/MHT_wyoung.do` | plain text | `3084a6cf63fe` |
| · | `Replication Brandon et al/code/mw_continuous.do` | plain text | `8040e8057276` |
| · | `Replication Brandon et al/code/name_posteriors.do` | LaTeX | `57ff0e37e48a` |
| · | `Replication Brandon et al/code/name_state_posteriors.do` | LaTeX | `7b77bd72359d` |
| · | `Replication Brandon et al/code/number_applications.do` | plain text | `e4920b1f4ca6` |
| · | `Replication Brandon et al/code/othergaps.do` | plain text | `2f63a59fcb81` |
| · | `Replication Brandon et al/code/pull_race_from_name.R` | plain text | `e4d8b4541dde` |
| · | `Replication Brandon et al/code/reg_probit.do` | plain text | `d7b8a7361ae4` |
| · | `Replication Brandon et al/code/speccurve_firmestab.do` | plain text | `d3693e0f9f8a` |
| · | `Replication Brandon et al/code/speccurve_nopre.do` | plain text | `6f8801d8ce1e` |
| · | `Replication Brandon et al/code/speccurve_posteffect.do` | plain text | `0b599f8d6ecb` |
| · | `Replication Brandon et al/code/speccurve_posteffect_nopre.do` | plain text | `73de70bf9da6` |
| · | `Replication Brandon et al/code/spillovers_order.do` | plain text | `607588979c1e` |
| · | `Replication Brandon et al/code/table1.do` | LaTeX | `6c1356ac6a9a` |
| · | `Replication Brandon et al/code/table2.do` | LaTeX | `d7abc4888149` |
| · | `Replication Brandon et al/code/table3.do` | plain text | `6b6138c045ff` |
| · | `Replication Brandon et al/code/top_vacancy_titles.do` | plain text | `f9b662f50e2c` |
| · | `Replication Brandon et al/data/.Rhistory` | plain text | `7691665869d0` |
| · | `Replication Brandon et al/data/acs.dta` | binary | `047950289973` |
| · | `Replication Brandon et al/data/applicant_names.dta` | binary | `f3970ff420bc` |
| · | `Replication Brandon et al/data/mht.dta` | binary | `cd67c16a3e1e` |
| · | `Replication Brandon et al/data/mw_2025.dta` | binary | `46fffa406079` |
| · | `Replication Brandon et al/data/mw_2025_titles.dta` | binary | `0adaa9b6546d` |
| · | `Replication Brandon et al/data/mw_highschools.dta` | binary | `b996feb7fc8c` |
| · | `Replication Brandon et al/data/mw_highschools.xlsx` | unknown | `e70001c82c7b` |
| · | `Replication Brandon et al/data/nhgis0024_ds244_20195_tract.csv` | CSV | `af3edb8e019c` |
| · | `Replication Brandon et al/data/race_prediction.csv` | CSV | `3712832adc51` |
| · | `Replication Brandon et al/data/ses.dta` | binary | `fa1f3594624c` |
| · | `Replication Brandon et al/License.txt` | plain text | `4d5652207c54` |
| · | `Replication Brandon et al/README_MW.docx` | unknown | `e1d0f8cec85b` |

</details>

## 3. Workflow steps

The records show 3 distinct workflow steps.

### Step 1: SIVACOR workflow execution (00_main.R) step 1

- **Ran:** 2026-09-16 18:47:42 to 2026-09-16 18:48:24 (42.5 s, as recorded by the TRS)
- **Input:** arrangement 0 “Before executing workflow” → **Output:** arrangement 1 “After executing workflow step 1”
- **Command** ‡: `/usr/local/bin/R --no-save --no-restore -f 00_main.R`, started in `/workspace/project/Replication Brandon et al/code`
- **Environment** ‡: Docker container `rocker/tidyverse:4.3.1`; host system Ubuntu 24.04.5 LTS, x86_64, AMD EPYC-Milan Processor, 8 CPUs, 29.4 GiB RAM (30 GB requested for the step)
- **Resources used** ‡: container ran 13.1 s; 16.5 CPU-seconds; peak 3.8 cores busy; peak memory 186 MiB; peak disk 146 MiB

<details>
<summary>System details</summary>


- **Image digest** ‡: `rocker/tidyverse@sha256:553443e1f1c12e97e2781ad93a65af63a40a85fb960175b433c6af99e138b39a`, 777 MiB
- **Host kernel** ‡: linux 7.0.0-31-generic
- **Disk** ‡: workspace 57.1 GiB
- **Container settings** ‡: system files read-only; runs as an unprivileged user (`1000:1000`); memory capped at 27.4 GiB; network access enabled; writable/visible locations: `/workspace` (read-write), `/tmp` (read-write)

</details>

**TRS attestations for this step:**
- ✓ Ran in an isolated environment (`EnvironmentIsolation`, warranted by `CanIsolateEnvironment`)
- ✓ Ran without intervention by the author (`NonInteractiveExecution`, warranted by `CanPreventAuthorIntervention`)
- ✓ The above were enforced technically (`CapabilitiesTechnicallyEnforced`, warranted by `CanEnforceCapabilitiesTechnically`)
- ✗ Internet isolation: not attested, so, by inference, not enforced (`CanProvideInternetIsolation` not invoked). The run settings ‡ also record network access as enabled (`network_disabled: false`).

**Change relative to the previous arrangement:**
🟦 ＋ **0** added ·
🟧 ≠ **1** changed ·
🟥 ✕ **0** removed ·
⬜ = 56 unchanged

<details>
<summary>🟧 ≠ Changed files (1)</summary>

- 🟧 ≠ `Replication Brandon et al/data/race_prediction.csv`

</details>

<details>
<summary>Complete file list of arrangement 1 “After executing workflow step 1” (57 files)</summary>

| Status | File | Type | Hash (first 12) |
| :----: | ---- | ---- | --------------- |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/.sivacorignore` | plain text | `1741a280ed1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/.Rhistory` | plain text | `06b6a4a3b5ea` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.do` | plain text | `fb1c876479eb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.R` | plain text | `b3901d745bbd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/any_response.do` | plain text | `a13cc8f83ba5` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_full.do` | plain text | `6e77e9408860` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_race.do` | plain text | `df0e1f46e8ae` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged.do` | plain text | `bfc08bf478d2` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged_bars.do` | plain text | `8dabdb543834` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_date.do` | plain text | `b7d54e5dc474` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/cleanfor_byraceged.do` | plain text | `369ec0c4dc84` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/composition_robustness.do` | LaTeX | `010fdba5119e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/config.do` | plain text | `7f5da82e03ed` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/event_study_pre.do` | plain text | `b4ce86d14239` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure2.do` | plain text | `5b9d75bd2064` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure3.do` | plain text | `12f17d00b374` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure4.do` | plain text | `5c18881fd4b8` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure5.do` | plain text | `d67f1c1302c6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure6.do` | plain text | `f1d84ec970a3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7a.do` | plain text | `5c10fa045870` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7b.do` | plain text | `4292a686a419` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure8.do` | plain text | `585ae606ca47` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figureI4.do` | plain text | `209658dc8dbb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_main.do` | plain text | `7e4d5d9eeecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_posteffect.do` | plain text | `91208df552b0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_KSIL.do` | plain text | `690bed5f69ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_proportion.do` | plain text | `eb3e726e46dc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/MHT_wyoung.do` | plain text | `3084a6cf63fe` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/mw_continuous.do` | plain text | `8040e8057276` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_posteriors.do` | LaTeX | `57ff0e37e48a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_state_posteriors.do` | LaTeX | `7b77bd72359d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/number_applications.do` | plain text | `e4920b1f4ca6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/othergaps.do` | plain text | `2f63a59fcb81` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/pull_race_from_name.R` | plain text | `e4d8b4541dde` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/reg_probit.do` | plain text | `d7b8a7361ae4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_firmestab.do` | plain text | `d3693e0f9f8a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_nopre.do` | plain text | `6f8801d8ce1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect.do` | plain text | `0b599f8d6ecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect_nopre.do` | plain text | `73de70bf9da6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/spillovers_order.do` | plain text | `607588979c1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table1.do` | LaTeX | `6c1356ac6a9a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table2.do` | LaTeX | `d7abc4888149` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table3.do` | plain text | `6b6138c045ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/top_vacancy_titles.do` | plain text | `f9b662f50e2c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/.Rhistory` | plain text | `7691665869d0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/acs.dta` | binary | `047950289973` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/applicant_names.dta` | binary | `f3970ff420bc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mht.dta` | binary | `cd67c16a3e1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025.dta` | binary | `46fffa406079` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025_titles.dta` | binary | `0adaa9b6546d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_highschools.dta` | binary | `b996feb7fc8c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_highschools.xlsx` | unknown | `e70001c82c7b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/nhgis0024_ds244_20195_tract.csv` | CSV | `af3edb8e019c` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/race_prediction.csv` | CSV | `b6e7b2537263` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/ses.dta` | binary | `fa1f3594624c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/License.txt` | plain text | `4d5652207c54` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/README_MW.docx` | unknown | `e1d0f8cec85b` |

</details>

### Step 2: SIVACOR workflow execution (00_main.do) step 2

- **Ran:** 2026-09-16 18:48:25 to 2026-09-16 19:48:54 (60 min 29 s, as recorded by the TRS)
- **Input:** arrangement 1 “After executing workflow step 1” → **Output:** arrangement 2 “After executing workflow step 2”
- **Command** ‡: `/usr/local/stata/stata-mp -b do 00_main.do`, started in `/workspace/project/Replication Brandon et al/code`
- **Environment** ‡: Docker container `dataeditors/stata18-mp:2026-06-02`; host system Ubuntu 24.04.5 LTS, x86_64, AMD EPYC-Milan Processor, 8 CPUs, 29.4 GiB RAM (30 GB requested for the step)
- **Resources used** ‡: container ran 60 min 11 s; 7.8 CPU-hours; peak 8.0 cores busy; peak memory 539 MiB; peak disk 201 MiB

<details>
<summary>System details</summary>


- **Image digest** ‡: `dataeditors/stata18-mp@sha256:a8a484b27a4f8a348022b3ad7ddef9248aaa011438f9a625dd324eefbcaf43f4`, 514 MiB
- **Host kernel** ‡: linux 7.0.0-31-generic
- **Disk** ‡: workspace 57.1 GiB
- **Container settings** ‡: system files read-only; runs as an unprivileged user (`1000:1000`); memory capped at 27.4 GiB; network access enabled; writable/visible locations: `/workspace` (read-write), `/tmp` (read-write), `/usr/local/stata/stata.lic` (read-only)

</details>

**TRS attestations for this step:**
- ✓ Ran in an isolated environment (`EnvironmentIsolation`, warranted by `CanIsolateEnvironment`)
- ✓ Ran without intervention by the author (`NonInteractiveExecution`, warranted by `CanPreventAuthorIntervention`)
- ✓ The above were enforced technically (`CapabilitiesTechnicallyEnforced`, warranted by `CanEnforceCapabilitiesTechnically`)
- ✗ Internet isolation: not attested, so, by inference, not enforced (`CanProvideInternetIsolation` not invoked). The run settings ‡ also record network access as enabled (`network_disabled: false`).

**Change relative to the previous arrangement:**
🟦 ＋ **65** added ·
🟧 ≠ **4** changed ·
🟥 ✕ **0** removed ·
⬜ = 53 unchanged

Added (types inferred from the TRO's MIME types): 31 PDF, 18 LaTeX, 6 plain text (possibly code, logs or data), 6 PNG image, 4 binary (possibly data).

<details>
<summary>Files of ambiguous type, by extension (10)</summary>

| Extension — recorded type | Files |
| ------------------------- | ----: |
| `.dta` — binary | 4 |
| `.log` — plain text | 1 |
| `.smcl` — plain text | 4 |
| `.tex` — plain text | 1 |

</details>


<details>
<summary>🟦 ＋ Added files (65)</summary>

- 🟦 ＋ `Replication Brandon et al/code/00_main.log`
- 🟦 ＋ `Replication Brandon et al/output/any_response.tex`
- 🟦 ＋ `Replication Brandon et al/output/balance_table_full.tex`
- 🟦 ＋ `Replication Brandon et al/output/balance_table_race.tex`
- 🟦 ＋ `Replication Brandon et al/output/callback_byraceged.png`
- 🟦 ＋ `Replication Brandon et al/output/callback_robust.tex`
- 🟦 ＋ `Replication Brandon et al/output/commoncoreofdatatogetexpen.pdf`
- 🟦 ＋ `Replication Brandon et al/output/composition_robustness.tex`
- 🟦 ＋ `Replication Brandon et al/output/continuous_mw.tex`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_AR.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_IL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_MO.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure2.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_AR.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_IL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_MO.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure4a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure4b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure5.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure6.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure7a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure7b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8c.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8d.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureh2a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureh2b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureI3.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureI4.pdf`
- 🟦 ＋ `Replication Brandon et al/output/GreatschoolsSummaryRating.pdf`
- 🟦 ＋ `Replication Brandon et al/output/log_speccurve_main.smcl`
- 🟦 ＋ `Replication Brandon et al/output/log_speccurve_main_nopre.smcl`
- 🟦 ＋ `Replication Brandon et al/output/log_speccurve_manual_posteffect.smcl`
- 🟦 ＋ `Replication Brandon et al/output/log_speccurve_manual_posteffect_nopre.smcl`
- 🟦 ＋ `Replication Brandon et al/output/main_results_diff_KSIL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/main_results_diff_prop.pdf`
- 🟦 ＋ `Replication Brandon et al/output/median_income.pdf`
- 🟦 ＋ `Replication Brandon et al/output/MHT.tex`
- 🟦 ＋ `Replication Brandon et al/output/name_posteriors.tex`
- 🟦 ＋ `Replication Brandon et al/output/name_state_posteriors.tex`
- 🟦 ＋ `Replication Brandon et al/output/number_applications.tex`
- 🟦 ＋ `Replication Brandon et al/output/order.tex`
- 🟦 ＋ `Replication Brandon et al/output/percent_college.pdf`
- 🟦 ＋ `Replication Brandon et al/output/percent_poverty.pdf`
- 🟦 ＋ `Replication Brandon et al/output/percent_white.pdf`
- 🟦 ＋ `Replication Brandon et al/output/probit.tex`
- 🟦 ＋ `Replication Brandon et al/output/reg_othergaps.tex`
- 🟦 ＋ `Replication Brandon et al/output/SES_descriptive.tex`
- 🟦 ＋ `Replication Brandon et al/output/SES_table.tex`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_estimates_nopre.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect_nopre.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_black_aa_firmestab.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_black_aa_nopre.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_post_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_post_nopre_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/spillovers.tex`
- 🟦 ＋ `Replication Brandon et al/output/table1.tex`
- 🟦 ＋ `Replication Brandon et al/output/table2.tex`
- 🟦 ＋ `Replication Brandon et al/output/table3.tex`
- 🟦 ＋ `Replication Brandon et al/output/top10_vacancy_titles.png`

</details>

<details>
<summary>🟧 ≠ Changed files (4)</summary>

- 🟧 ≠ `Replication Brandon et al/data/acs.dta`
- 🟧 ≠ `Replication Brandon et al/data/mht.dta`
- 🟧 ≠ `Replication Brandon et al/data/mw_highschools.dta`
- 🟧 ≠ `Replication Brandon et al/data/ses.dta`

</details>

<details>
<summary>Complete file list of arrangement 2 “After executing workflow step 2” (122 files)</summary>

| Status | File | Type | Hash (first 12) |
| :----: | ---- | ---- | --------------- |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/.sivacorignore` | plain text | `1741a280ed1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/.Rhistory` | plain text | `06b6a4a3b5ea` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.do` | plain text | `fb1c876479eb` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/code/00_main.log` | plain text | `16465401023d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.R` | plain text | `b3901d745bbd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/any_response.do` | plain text | `a13cc8f83ba5` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_full.do` | plain text | `6e77e9408860` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_race.do` | plain text | `df0e1f46e8ae` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged.do` | plain text | `bfc08bf478d2` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged_bars.do` | plain text | `8dabdb543834` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_date.do` | plain text | `b7d54e5dc474` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/cleanfor_byraceged.do` | plain text | `369ec0c4dc84` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/composition_robustness.do` | LaTeX | `010fdba5119e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/config.do` | plain text | `7f5da82e03ed` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/event_study_pre.do` | plain text | `b4ce86d14239` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure2.do` | plain text | `5b9d75bd2064` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure3.do` | plain text | `12f17d00b374` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure4.do` | plain text | `5c18881fd4b8` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure5.do` | plain text | `d67f1c1302c6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure6.do` | plain text | `f1d84ec970a3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7a.do` | plain text | `5c10fa045870` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7b.do` | plain text | `4292a686a419` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure8.do` | plain text | `585ae606ca47` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figureI4.do` | plain text | `209658dc8dbb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_main.do` | plain text | `7e4d5d9eeecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_posteffect.do` | plain text | `91208df552b0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_KSIL.do` | plain text | `690bed5f69ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_proportion.do` | plain text | `eb3e726e46dc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/MHT_wyoung.do` | plain text | `3084a6cf63fe` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/mw_continuous.do` | plain text | `8040e8057276` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_posteriors.do` | LaTeX | `57ff0e37e48a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_state_posteriors.do` | LaTeX | `7b77bd72359d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/number_applications.do` | plain text | `e4920b1f4ca6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/othergaps.do` | plain text | `2f63a59fcb81` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/pull_race_from_name.R` | plain text | `e4d8b4541dde` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/reg_probit.do` | plain text | `d7b8a7361ae4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_firmestab.do` | plain text | `d3693e0f9f8a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_nopre.do` | plain text | `6f8801d8ce1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect.do` | plain text | `0b599f8d6ecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect_nopre.do` | plain text | `73de70bf9da6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/spillovers_order.do` | plain text | `607588979c1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table1.do` | LaTeX | `6c1356ac6a9a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table2.do` | LaTeX | `d7abc4888149` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table3.do` | plain text | `6b6138c045ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/top_vacancy_titles.do` | plain text | `f9b662f50e2c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/.Rhistory` | plain text | `7691665869d0` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/acs.dta` | binary | `eb73424d8c89` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/applicant_names.dta` | binary | `f3970ff420bc` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/mht.dta` | binary | `1484f3dc61b7` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025.dta` | binary | `46fffa406079` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025_titles.dta` | binary | `0adaa9b6546d` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/mw_highschools.dta` | binary | `d5bc81ec9e5e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_highschools.xlsx` | unknown | `e70001c82c7b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/nhgis0024_ds244_20195_tract.csv` | CSV | `af3edb8e019c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/race_prediction.csv` | CSV | `b6e7b2537263` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/ses.dta` | binary | `cd0c04c88d77` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/License.txt` | plain text | `4d5652207c54` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/any_response.tex` | LaTeX | `c2be11c68ac4` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/balance_table_full.tex` | LaTeX | `0ac812d0ae96` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/balance_table_race.tex` | LaTeX | `8ae72a61ab29` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/callback_byraceged.png` | PNG image | `a9a6c0d1416f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/callback_robust.tex` | LaTeX | `f2cdb4c5c004` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/commoncoreofdatatogetexpen.pdf` | PDF | `77d95d2e89bf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/composition_robustness.tex` | LaTeX | `c5e5e0c43fcd` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/continuous_mw.tex` | LaTeX | `0cfd96674645` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre.pdf` | PDF | `da5cb78048a8` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_AR.pdf` | PDF | `a8ff596e1b49` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_IL.pdf` | PDF | `2cbcf369de6f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_MO.pdf` | PDF | `f2796be2aeac` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure2.pdf` | PDF | `5dc494326f0f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_AR.pdf` | PDF | `25b7deb2ad1c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_IL.pdf` | PDF | `b5aa6ea92d6c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_MO.pdf` | PDF | `04085d54311f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3a.pdf` | PDF | `a9db82dfee82` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure4a.pdf` | PDF | `8ab1cc518b7f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure4b.pdf` | PDF | `b3b82c0a0c86` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure5.pdf` | PDF | `7fbd4655e4ce` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure6.pdf` | PDF | `3901f9751804` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure7a.pdf` | PDF | `ff6fd61079cd` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure7b.pdf` | PDF | `c88d756eb886` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8a.pdf` | PDF | `075cd627af5f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8b.pdf` | PDF | `d328b71e71b1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8c.pdf` | PDF | `908e0ebfdc12` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8d.pdf` | PDF | `b1e43152e305` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureh2a.pdf` | PDF | `dd2de0353057` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureh2b.pdf` | PDF | `1cf3727300e1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureI3.pdf` | PDF | `b861d8f8ea7e` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureI4.pdf` | PDF | `c4e04714d625` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/GreatschoolsSummaryRating.pdf` | PDF | `01e7e5df0785` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/log_speccurve_main.smcl` | plain text | `779c1f70cf90` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/log_speccurve_main_nopre.smcl` | plain text | `bfb6900e685c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/log_speccurve_manual_posteffect.smcl` | plain text | `4de8e6729bf0` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/log_speccurve_manual_posteffect_nopre.smcl` | plain text | `8609f437020a` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/main_results_diff_KSIL.pdf` | PDF | `bdc8ff865c5b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/main_results_diff_prop.pdf` | PDF | `e5f3e97ec896` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/median_income.pdf` | PDF | `21275696de5a` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/MHT.tex` | LaTeX | `68561c337ff7` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/name_posteriors.tex` | LaTeX | `f291172f2bcf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/name_state_posteriors.tex` | LaTeX | `375aec9c6dd1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/number_applications.tex` | LaTeX | `ff0c37b77901` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/order.tex` | LaTeX | `a025ba87cdaf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_college.pdf` | PDF | `255884848631` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_poverty.pdf` | PDF | `1f45d1ba4ef3` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_white.pdf` | PDF | `19520633e40f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/probit.tex` | LaTeX | `7fdf4a9bac5e` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/reg_othergaps.tex` | plain text | `cc18c9409da0` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/SES_descriptive.tex` | LaTeX | `12879c0e86e9` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/SES_table.tex` | LaTeX | `edee1fc29cd4` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_estimates.dta` | binary | `787171c7b440` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_estimates_nopre.dta` | binary | `f25409dafa6b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect.png` | PNG image | `20db154299df` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect_nopre.png` | PNG image | `f335e2e36a1b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_firmestab.png` | PNG image | `e2c978d48485` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_nopre.png` | PNG image | `a3332cd384f3` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_post_estimates.dta` | binary | `942dedab223d` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_post_nopre_estimates.dta` | binary | `755c72b6da05` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/spillovers.tex` | LaTeX | `3137e52512f9` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table1.tex` | LaTeX | `06263770ea3b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table2.tex` | LaTeX | `97c9cd1189bb` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table3.tex` | LaTeX | `2e9875d5147c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/top10_vacancy_titles.png` | PNG image | `4af57c3ea75b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/README_MW.docx` | unknown | `e1d0f8cec85b` |

</details>

### Step 3: SIVACOR Workspace pruning step

- **Ran:** 2026-09-16 19:48:55 to 2026-09-16 19:48:55 (under 0.1 s, as recorded by the TRS)
- **Input:** arrangement 2 “After executing workflow step 2” → **Output:** arrangement 3 “After executing workflow step 3”
- **Environment:** no container recorded for this step

**TRS attestations for this step:**
- ✗ Environment isolation: not attested, so, by inference, not enforced (`CanIsolateEnvironment` not invoked)
- ✗ Internet isolation: not attested, so, by inference, not enforced (`CanProvideInternetIsolation` not invoked)
- ✗ Prevention of author intervention: not attested, so, by inference, not enforced (`CanPreventAuthorIntervention` not invoked)
- ✗ Technical enforcement: not attested, so, by inference, not enforced (`CanEnforceCapabilitiesTechnically` not invoked)

**Change relative to the previous arrangement:**
🟦 ＋ **0** added ·
🟧 ≠ **0** changed ·
🟥 ✕ **9** removed ·
⬜ = 113 unchanged

<details>
<summary>🟥 ✕ Removed files (9)</summary>

- 🟥 ✕ `Replication Brandon et al/code/.Rhistory`
- 🟥 ✕ `Replication Brandon et al/data/.Rhistory`
- 🟥 ✕ `Replication Brandon et al/data/mw_highschools.dta`
- 🟥 ✕ `Replication Brandon et al/data/mw_highschools.xlsx`
- 🟥 ✕ `Replication Brandon et al/data/ses.dta`
- 🟥 ✕ `Replication Brandon et al/output/log_speccurve_main.smcl`
- 🟥 ✕ `Replication Brandon et al/output/log_speccurve_main_nopre.smcl`
- 🟥 ✕ `Replication Brandon et al/output/log_speccurve_manual_posteffect.smcl`
- 🟥 ✕ `Replication Brandon et al/output/log_speccurve_manual_posteffect_nopre.smcl`

</details>

<details>
<summary>Complete file list of arrangement 3 “After executing workflow step 3” (113 files, 9 removed shown as gaps)</summary>

| Status | File | Type | Hash (first 12) |
| :----: | ---- | ---- | --------------- |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/.sivacorignore` | plain text | `1741a280ed1e` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/code/.Rhistory`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.do` | plain text | `fb1c876479eb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.log` | plain text | `16465401023d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.R` | plain text | `b3901d745bbd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/any_response.do` | plain text | `a13cc8f83ba5` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_full.do` | plain text | `6e77e9408860` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_race.do` | plain text | `df0e1f46e8ae` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged.do` | plain text | `bfc08bf478d2` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged_bars.do` | plain text | `8dabdb543834` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_date.do` | plain text | `b7d54e5dc474` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/cleanfor_byraceged.do` | plain text | `369ec0c4dc84` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/composition_robustness.do` | LaTeX | `010fdba5119e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/config.do` | plain text | `7f5da82e03ed` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/event_study_pre.do` | plain text | `b4ce86d14239` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure2.do` | plain text | `5b9d75bd2064` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure3.do` | plain text | `12f17d00b374` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure4.do` | plain text | `5c18881fd4b8` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure5.do` | plain text | `d67f1c1302c6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure6.do` | plain text | `f1d84ec970a3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7a.do` | plain text | `5c10fa045870` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7b.do` | plain text | `4292a686a419` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure8.do` | plain text | `585ae606ca47` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figureI4.do` | plain text | `209658dc8dbb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_main.do` | plain text | `7e4d5d9eeecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_posteffect.do` | plain text | `91208df552b0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_KSIL.do` | plain text | `690bed5f69ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_proportion.do` | plain text | `eb3e726e46dc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/MHT_wyoung.do` | plain text | `3084a6cf63fe` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/mw_continuous.do` | plain text | `8040e8057276` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_posteriors.do` | LaTeX | `57ff0e37e48a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_state_posteriors.do` | LaTeX | `7b77bd72359d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/number_applications.do` | plain text | `e4920b1f4ca6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/othergaps.do` | plain text | `2f63a59fcb81` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/pull_race_from_name.R` | plain text | `e4d8b4541dde` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/reg_probit.do` | plain text | `d7b8a7361ae4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_firmestab.do` | plain text | `d3693e0f9f8a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_nopre.do` | plain text | `6f8801d8ce1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect.do` | plain text | `0b599f8d6ecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect_nopre.do` | plain text | `73de70bf9da6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/spillovers_order.do` | plain text | `607588979c1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table1.do` | LaTeX | `6c1356ac6a9a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table2.do` | LaTeX | `d7abc4888149` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table3.do` | plain text | `6b6138c045ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/top_vacancy_titles.do` | plain text | `f9b662f50e2c` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/.Rhistory`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/acs.dta` | binary | `eb73424d8c89` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/applicant_names.dta` | binary | `f3970ff420bc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mht.dta` | binary | `1484f3dc61b7` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025.dta` | binary | `46fffa406079` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025_titles.dta` | binary | `0adaa9b6546d` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/mw_highschools.dta`~~ | | *(gap: removed)* |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/mw_highschools.xlsx`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/nhgis0024_ds244_20195_tract.csv` | CSV | `af3edb8e019c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/race_prediction.csv` | CSV | `b6e7b2537263` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/ses.dta`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/License.txt` | plain text | `4d5652207c54` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/any_response.tex` | LaTeX | `c2be11c68ac4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/balance_table_full.tex` | LaTeX | `0ac812d0ae96` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/balance_table_race.tex` | LaTeX | `8ae72a61ab29` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/callback_byraceged.png` | PNG image | `a9a6c0d1416f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/callback_robust.tex` | LaTeX | `f2cdb4c5c004` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/commoncoreofdatatogetexpen.pdf` | PDF | `77d95d2e89bf` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/composition_robustness.tex` | LaTeX | `c5e5e0c43fcd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/continuous_mw.tex` | LaTeX | `0cfd96674645` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/event_study_pre.pdf` | PDF | `da5cb78048a8` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/event_study_pre_AR.pdf` | PDF | `a8ff596e1b49` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/event_study_pre_IL.pdf` | PDF | `2cbcf369de6f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/event_study_pre_MO.pdf` | PDF | `f2796be2aeac` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure2.pdf` | PDF | `5dc494326f0f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure3_AR.pdf` | PDF | `25b7deb2ad1c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure3_IL.pdf` | PDF | `b5aa6ea92d6c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure3_MO.pdf` | PDF | `04085d54311f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure3a.pdf` | PDF | `a9db82dfee82` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure4a.pdf` | PDF | `8ab1cc518b7f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure4b.pdf` | PDF | `b3b82c0a0c86` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure5.pdf` | PDF | `7fbd4655e4ce` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure6.pdf` | PDF | `3901f9751804` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure7a.pdf` | PDF | `ff6fd61079cd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure7b.pdf` | PDF | `c88d756eb886` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure8a.pdf` | PDF | `075cd627af5f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure8b.pdf` | PDF | `d328b71e71b1` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure8c.pdf` | PDF | `908e0ebfdc12` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figure8d.pdf` | PDF | `b1e43152e305` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figureh2a.pdf` | PDF | `dd2de0353057` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figureh2b.pdf` | PDF | `1cf3727300e1` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figureI3.pdf` | PDF | `b861d8f8ea7e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/figureI4.pdf` | PDF | `c4e04714d625` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/GreatschoolsSummaryRating.pdf` | PDF | `01e7e5df0785` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/output/log_speccurve_main.smcl`~~ | | *(gap: removed)* |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/output/log_speccurve_main_nopre.smcl`~~ | | *(gap: removed)* |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/output/log_speccurve_manual_posteffect.smcl`~~ | | *(gap: removed)* |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/output/log_speccurve_manual_posteffect_nopre.smcl`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/main_results_diff_KSIL.pdf` | PDF | `bdc8ff865c5b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/main_results_diff_prop.pdf` | PDF | `e5f3e97ec896` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/median_income.pdf` | PDF | `21275696de5a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/MHT.tex` | LaTeX | `68561c337ff7` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/name_posteriors.tex` | LaTeX | `f291172f2bcf` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/name_state_posteriors.tex` | LaTeX | `375aec9c6dd1` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/number_applications.tex` | LaTeX | `ff0c37b77901` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/order.tex` | LaTeX | `a025ba87cdaf` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/percent_college.pdf` | PDF | `255884848631` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/percent_poverty.pdf` | PDF | `1f45d1ba4ef3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/percent_white.pdf` | PDF | `19520633e40f` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/probit.tex` | LaTeX | `7fdf4a9bac5e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/reg_othergaps.tex` | plain text | `cc18c9409da0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/SES_descriptive.tex` | LaTeX | `12879c0e86e9` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/SES_table.tex` | LaTeX | `edee1fc29cd4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_estimates.dta` | binary | `787171c7b440` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_estimates_nopre.dta` | binary | `f25409dafa6b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect.png` | PNG image | `20db154299df` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect_nopre.png` | PNG image | `f335e2e36a1b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_firmestab.png` | PNG image | `e2c978d48485` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_nopre.png` | PNG image | `a3332cd384f3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_post_estimates.dta` | binary | `942dedab223d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/speccurve_post_nopre_estimates.dta` | binary | `755c72b6da05` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/spillovers.tex` | LaTeX | `3137e52512f9` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/table1.tex` | LaTeX | `06263770ea3b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/table2.tex` | LaTeX | `97c9cd1189bb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/table3.tex` | LaTeX | `2e9875d5147c` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/output/top10_vacancy_titles.png` | PNG image | `4af57c3ea75b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/README_MW.docx` | unknown | `e1d0f8cec85b` |

</details>

## 4. Summary analysis

Comparing the final **arrangement 3 “After executing workflow step 3”** with the submitted **arrangement 0 “Before executing workflow”**.

Start: **57** files. End: **113** files.

🟦 ＋ **61** added ·
🟧 ≠ **3** changed ·
🟥 ✕ **5** removed ·
⬜ = 49 unchanged

Added by the computation (types inferred from the TRO's MIME types): 31 PDF, 18 LaTeX, 6 PNG image, 4 binary (possibly data), 2 plain text (possibly code, logs or data).

<details>
<summary>Files of ambiguous type, by extension (6)</summary>

| Extension — recorded type | Files |
| ------------------------- | ----: |
| `.dta` — binary | 4 |
| `.log` — plain text | 1 |
| `.tex` — plain text | 1 |

</details>


<details>
<summary>🟦 ＋ Added files (61)</summary>

- 🟦 ＋ `Replication Brandon et al/code/00_main.log`
- 🟦 ＋ `Replication Brandon et al/output/any_response.tex`
- 🟦 ＋ `Replication Brandon et al/output/balance_table_full.tex`
- 🟦 ＋ `Replication Brandon et al/output/balance_table_race.tex`
- 🟦 ＋ `Replication Brandon et al/output/callback_byraceged.png`
- 🟦 ＋ `Replication Brandon et al/output/callback_robust.tex`
- 🟦 ＋ `Replication Brandon et al/output/commoncoreofdatatogetexpen.pdf`
- 🟦 ＋ `Replication Brandon et al/output/composition_robustness.tex`
- 🟦 ＋ `Replication Brandon et al/output/continuous_mw.tex`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_AR.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_IL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/event_study_pre_MO.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure2.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_AR.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_IL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3_MO.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure3a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure4a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure4b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure5.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure6.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure7a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure7b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8c.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figure8d.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureh2a.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureh2b.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureI3.pdf`
- 🟦 ＋ `Replication Brandon et al/output/figureI4.pdf`
- 🟦 ＋ `Replication Brandon et al/output/GreatschoolsSummaryRating.pdf`
- 🟦 ＋ `Replication Brandon et al/output/main_results_diff_KSIL.pdf`
- 🟦 ＋ `Replication Brandon et al/output/main_results_diff_prop.pdf`
- 🟦 ＋ `Replication Brandon et al/output/median_income.pdf`
- 🟦 ＋ `Replication Brandon et al/output/MHT.tex`
- 🟦 ＋ `Replication Brandon et al/output/name_posteriors.tex`
- 🟦 ＋ `Replication Brandon et al/output/name_state_posteriors.tex`
- 🟦 ＋ `Replication Brandon et al/output/number_applications.tex`
- 🟦 ＋ `Replication Brandon et al/output/order.tex`
- 🟦 ＋ `Replication Brandon et al/output/percent_college.pdf`
- 🟦 ＋ `Replication Brandon et al/output/percent_poverty.pdf`
- 🟦 ＋ `Replication Brandon et al/output/percent_white.pdf`
- 🟦 ＋ `Replication Brandon et al/output/probit.tex`
- 🟦 ＋ `Replication Brandon et al/output/reg_othergaps.tex`
- 🟦 ＋ `Replication Brandon et al/output/SES_descriptive.tex`
- 🟦 ＋ `Replication Brandon et al/output/SES_table.tex`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_estimates_nopre.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect_nopre.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_black_aa_firmestab.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_manual_black_aa_nopre.png`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_post_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/speccurve_post_nopre_estimates.dta`
- 🟦 ＋ `Replication Brandon et al/output/spillovers.tex`
- 🟦 ＋ `Replication Brandon et al/output/table1.tex`
- 🟦 ＋ `Replication Brandon et al/output/table2.tex`
- 🟦 ＋ `Replication Brandon et al/output/table3.tex`
- 🟦 ＋ `Replication Brandon et al/output/top10_vacancy_titles.png`

</details>

<details>
<summary>🟧 ≠ Changed files (3)</summary>

- 🟧 ≠ `Replication Brandon et al/data/acs.dta`
- 🟧 ≠ `Replication Brandon et al/data/mht.dta`
- 🟧 ≠ `Replication Brandon et al/data/race_prediction.csv`

</details>

<details>
<summary>🟥 ✕ Removed files (5)</summary>

- 🟥 ✕ `Replication Brandon et al/code/.Rhistory`
- 🟥 ✕ `Replication Brandon et al/data/.Rhistory`
- 🟥 ✕ `Replication Brandon et al/data/mw_highschools.dta`
- 🟥 ✕ `Replication Brandon et al/data/mw_highschools.xlsx`
- 🟥 ✕ `Replication Brandon et al/data/ses.dta`

</details>

<details>
<summary>Complete file list of arrangement 3 “After executing workflow step 3” (113 files, 5 removed shown as gaps)</summary>

| Status | File | Type | Hash (first 12) |
| :----: | ---- | ---- | --------------- |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/.sivacorignore` | plain text | `1741a280ed1e` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/code/.Rhistory`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.do` | plain text | `fb1c876479eb` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/code/00_main.log` | plain text | `16465401023d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/00_main.R` | plain text | `b3901d745bbd` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/any_response.do` | plain text | `a13cc8f83ba5` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_full.do` | plain text | `6e77e9408860` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/balance_table_race.do` | plain text | `df0e1f46e8ae` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged.do` | plain text | `bfc08bf478d2` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_byraceged_bars.do` | plain text | `8dabdb543834` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/callback_date.do` | plain text | `b7d54e5dc474` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/cleanfor_byraceged.do` | plain text | `369ec0c4dc84` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/composition_robustness.do` | LaTeX | `010fdba5119e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/config.do` | plain text | `7f5da82e03ed` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/event_study_pre.do` | plain text | `b4ce86d14239` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure2.do` | plain text | `5b9d75bd2064` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure3.do` | plain text | `12f17d00b374` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure4.do` | plain text | `5c18881fd4b8` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure5.do` | plain text | `d67f1c1302c6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure6.do` | plain text | `f1d84ec970a3` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7a.do` | plain text | `5c10fa045870` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure7b.do` | plain text | `4292a686a419` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figure8.do` | plain text | `585ae606ca47` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/figureI4.do` | plain text | `209658dc8dbb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_main.do` | plain text | `7e4d5d9eeecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/gen_speccurve_posteffect.do` | plain text | `91208df552b0` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_KSIL.do` | plain text | `690bed5f69ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/main_results_proportion.do` | plain text | `eb3e726e46dc` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/MHT_wyoung.do` | plain text | `3084a6cf63fe` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/mw_continuous.do` | plain text | `8040e8057276` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_posteriors.do` | LaTeX | `57ff0e37e48a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/name_state_posteriors.do` | LaTeX | `7b77bd72359d` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/number_applications.do` | plain text | `e4920b1f4ca6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/othergaps.do` | plain text | `2f63a59fcb81` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/pull_race_from_name.R` | plain text | `e4d8b4541dde` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/reg_probit.do` | plain text | `d7b8a7361ae4` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_firmestab.do` | plain text | `d3693e0f9f8a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_nopre.do` | plain text | `6f8801d8ce1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect.do` | plain text | `0b599f8d6ecb` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/speccurve_posteffect_nopre.do` | plain text | `73de70bf9da6` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/spillovers_order.do` | plain text | `607588979c1e` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table1.do` | LaTeX | `6c1356ac6a9a` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table2.do` | LaTeX | `d7abc4888149` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/table3.do` | plain text | `6b6138c045ff` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/code/top_vacancy_titles.do` | plain text | `f9b662f50e2c` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/.Rhistory`~~ | | *(gap: removed)* |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/acs.dta` | binary | `eb73424d8c89` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/applicant_names.dta` | binary | `f3970ff420bc` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/mht.dta` | binary | `1484f3dc61b7` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025.dta` | binary | `46fffa406079` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/mw_2025_titles.dta` | binary | `0adaa9b6546d` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/mw_highschools.dta`~~ | | *(gap: removed)* |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/mw_highschools.xlsx`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/data/nhgis0024_ds244_20195_tract.csv` | CSV | `af3edb8e019c` |
| <span style="color:#E69F00">🟧 ≠</span> | `Replication Brandon et al/data/race_prediction.csv` | CSV | `b6e7b2537263` |
| <span style="color:#D55E00">🟥 ✕</span> | ~~`Replication Brandon et al/data/ses.dta`~~ | | *(gap: removed)* |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/License.txt` | plain text | `4d5652207c54` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/any_response.tex` | LaTeX | `c2be11c68ac4` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/balance_table_full.tex` | LaTeX | `0ac812d0ae96` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/balance_table_race.tex` | LaTeX | `8ae72a61ab29` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/callback_byraceged.png` | PNG image | `a9a6c0d1416f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/callback_robust.tex` | LaTeX | `f2cdb4c5c004` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/commoncoreofdatatogetexpen.pdf` | PDF | `77d95d2e89bf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/composition_robustness.tex` | LaTeX | `c5e5e0c43fcd` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/continuous_mw.tex` | LaTeX | `0cfd96674645` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre.pdf` | PDF | `da5cb78048a8` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_AR.pdf` | PDF | `a8ff596e1b49` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_IL.pdf` | PDF | `2cbcf369de6f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/event_study_pre_MO.pdf` | PDF | `f2796be2aeac` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure2.pdf` | PDF | `5dc494326f0f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_AR.pdf` | PDF | `25b7deb2ad1c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_IL.pdf` | PDF | `b5aa6ea92d6c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3_MO.pdf` | PDF | `04085d54311f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure3a.pdf` | PDF | `a9db82dfee82` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure4a.pdf` | PDF | `8ab1cc518b7f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure4b.pdf` | PDF | `b3b82c0a0c86` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure5.pdf` | PDF | `7fbd4655e4ce` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure6.pdf` | PDF | `3901f9751804` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure7a.pdf` | PDF | `ff6fd61079cd` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure7b.pdf` | PDF | `c88d756eb886` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8a.pdf` | PDF | `075cd627af5f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8b.pdf` | PDF | `d328b71e71b1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8c.pdf` | PDF | `908e0ebfdc12` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figure8d.pdf` | PDF | `b1e43152e305` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureh2a.pdf` | PDF | `dd2de0353057` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureh2b.pdf` | PDF | `1cf3727300e1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureI3.pdf` | PDF | `b861d8f8ea7e` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/figureI4.pdf` | PDF | `c4e04714d625` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/GreatschoolsSummaryRating.pdf` | PDF | `01e7e5df0785` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/main_results_diff_KSIL.pdf` | PDF | `bdc8ff865c5b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/main_results_diff_prop.pdf` | PDF | `e5f3e97ec896` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/median_income.pdf` | PDF | `21275696de5a` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/MHT.tex` | LaTeX | `68561c337ff7` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/name_posteriors.tex` | LaTeX | `f291172f2bcf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/name_state_posteriors.tex` | LaTeX | `375aec9c6dd1` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/number_applications.tex` | LaTeX | `ff0c37b77901` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/order.tex` | LaTeX | `a025ba87cdaf` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_college.pdf` | PDF | `255884848631` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_poverty.pdf` | PDF | `1f45d1ba4ef3` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/percent_white.pdf` | PDF | `19520633e40f` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/probit.tex` | LaTeX | `7fdf4a9bac5e` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/reg_othergaps.tex` | plain text | `cc18c9409da0` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/SES_descriptive.tex` | LaTeX | `12879c0e86e9` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/SES_table.tex` | LaTeX | `edee1fc29cd4` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_estimates.dta` | binary | `787171c7b440` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_estimates_nopre.dta` | binary | `f25409dafa6b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect.png` | PNG image | `20db154299df` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_aa_firmestab_posteffect_nopre.png` | PNG image | `f335e2e36a1b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_firmestab.png` | PNG image | `e2c978d48485` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_manual_black_aa_nopre.png` | PNG image | `a3332cd384f3` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_post_estimates.dta` | binary | `942dedab223d` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/speccurve_post_nopre_estimates.dta` | binary | `755c72b6da05` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/spillovers.tex` | LaTeX | `3137e52512f9` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table1.tex` | LaTeX | `06263770ea3b` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table2.tex` | LaTeX | `97c9cd1189bb` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/table3.tex` | LaTeX | `2e9875d5147c` |
| <span style="color:#0072B2">🟦 ＋</span> | `Replication Brandon et al/output/top10_vacancy_titles.png` | PNG image | `4af57c3ea75b` |
| <span style="color:#666666">⬜ =</span> | `Replication Brandon et al/README_MW.docx` | unknown | `e1d0f8cec85b` |

</details>

## How to verify this archive

This report is a human-readable version of the authoritative records of the TRO: the declaration (`.jsonld`), its signature (`.sig`) and its trusted timestamp (`.tsr`). Anyone can check, independently of the TRS, that the files delivered are exactly the files declared.

### Signature check done when this report was generated

✓ **The signature is valid.** The TRS's public key was obtained through the TRS's Web Key Directory (WKD), for `admin@sivacor.org`. Checked 2026-12-13 18:47 UTC with tro-utils 0.6.1.

<details>
<summary>Command and output</summary>

```bash
gpg --auto-key-locate clear,nodefault,wkd --locate-keys admin@sivacor.org
tro-utils verify-signature --fingerprint F7DB48539F207AD4612DC408D8BB2071862AFF4A tro/tro-6aaae3772389eb9ef67165c8.jsonld
```

```text
GnuPG's own WKD lookup failed here; the key was fetched from the same WKD URL directly: https://openpgpkey.sivacor.org/.well-known/openpgpkey/sivacor.org/hu/4y36rkzdjnzmk3oxaekyi5biowgr5kcz
Signature: OK
Signed by: Admin SIVACOR <admin@sivacor.org>
Key fingerprint: F7DB48539F207AD4612DC408D8BB2071862AFF4A
Key confirmed by: the fingerprint you gave
Key trust: TRUST_UNDEFINED
```

</details>

**Fingerprint of all declared file contents** (`sha256`): `4a8706750c2ee39e128f4f83c8b12ee8fef47ad2eea57267b8d53100a3a2d2b4`. This single value changes if any declared file's content changes; it is covered by the signature.

### Checking it yourself

Follow the verification commands in the [tro-utils documentation](https://tro-utils.readthedocs.io/en/latest/usage.html#commands) (`verify-package`, `verify-signature`, `verify-timestamp`).

Checking the signature needs the TRS's public key, which is deliberately **not** part of this archive. Obtain it from the locations that the TRS designates on its own website (https://sivacor.org/), and before relying on it, compare its fingerprint with the one the TRS publishes there.

<details>
<summary>Commands for this archive</summary>

```bash
# 1. Files: do the delivered files match the final arrangement?
tro-utils verify-package tro/tro-6aaae3772389eb9ef67165c8.jsonld <DIRECTORY-WITH-THE-FILES> --arrangement-id arrangement/3 --verbose

# 2. The TRS's public key, from where the TRS designates; use the line that applies
gpg --auto-key-locate clear,nodefault,wkd --locate-keys <ADDRESS>     # Web Key Directory
gpg --keyserver <KEY-SERVER> --recv-keys <FINGERPRINT>                # key server
gpg --import <KEY-FILE>                                               # key file
#    then compare its fingerprint with the one the TRS publishes
gpg --fingerprint <FINGERPRINT>

# 3. Signature, checked with GnuPG alone ...
gpg --verify tro/tro-6aaae3772389eb9ef67165c8.sig tro/tro-6aaae3772389eb9ef67165c8.jsonld
#    ... or with tro-utils, against your keyring and that fingerprint
tro-utils verify-signature tro/tro-6aaae3772389eb9ef67165c8.jsonld --fingerprint <FINGERPRINT>

# 4. Trusted timestamp
tro-utils verify-timestamp tro/tro-6aaae3772389eb9ef67165c8.jsonld

# For comparison: the key embedded in the TRO (requires jq); its fingerprint
# must be the same as in step 2
jq -r '."@graph"[0]."trov:wasAssembledBy"."trov:publicKey"' tro/tro-6aaae3772389eb9ef67165c8.jsonld | gpg --show-keys
```

</details>

Notes:
- Only the final arrangement 3 “After executing workflow step 3” (`arrangement/3`) is expected to match the delivered files. Earlier arrangements describe intermediate states that are not shipped.
- Times are as recorded in the TRO; where it gives no time zone, none is shown.
- This report was generated with: `python make-report.py tro/tro-6aaae3772389eb9ef67165c8.jsonld -t human-readable-report-sivacor.jinja2 -o REPORT-sivacor.md --trs-key-wkd admin@sivacor.org --fingerprint F7DB48539F207AD4612DC408D8BB2071862AFF4A`.