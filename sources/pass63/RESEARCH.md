# Pass 63 — weekly fill pass from Jeff's Dec 15 Drive upload + ROTAPRO non-US source check (2026-12-16) — /preview/ only

## New library documents
- `cd /workspace/cardio-sources && git pull`: up to date at f8b7a58.
- `git diff --name-status 85f98e2 f8b7a58 -- coronary/`: no changes. No commit after the coronary seed 85f98e2 touched coronary/.
- f8b7a58 adds 106 PDFs: crm 31, ep 60, endovascular 14, structural 1 (commit message lists CRM, EP, Endovascular, 1 Structural). INDEX.csv "Drive upload 2026-12-15" rows: same split, 0 coronary.
- Google Drive "Cardio Cross-Reference Sources" > Coronary (1ckCHe8pCmK7wosQUiurejlkrEenI-bhY): empty.
- Result: no new coronary manuals, so no gap fills from new documents. No web search.

## ROTAPRO Console Guide IC-566001-AB
- Local copy sources/pass12/docs/rotapro-console.pdf (md5 7e95d901…, same as download 087 in coronary-lib-work). p.13: "Information contained herein is for use or distribution outside the US, France, and Japan only." Confirmed non-US; logged.
- Cells citing it (provenance before pass 63): diameters_mm, burr_sizes_mm, guide_compat, crossing_profile_in, tip_profile_in, pulses_or_runs (all p.11 "Burr & Catheter Sizing" table).
- US exact-model sources checked:
  - Library `search.py ROTAPRO --guide coronary` (and Rotablator, ROTAWIRE, "burr speed"): only FDA 510(k) K220962. K220962 pp.5–6 give catheter length / sheath OD 135 cm/1.4 mm for IC ROTAPRO (reference device); no burr sizes in inches, guide IDs or rpm.
  - BSC US ROTAPRO page (saved sources/pass13/docs/rotapro-bsc-us-page.html; "United States - EN"): ordering table "ROTAPRO Pre-Connected Burr and Advancing Device" lists Burr Size 1.25 / 1.5 / 1.75 / 2.0 / 2.15 / 2.25 / 2.38 / 2.5 mm, Length 135 cm. No inch burr diameters, guide catheter IDs or rpm.
  - DailyMed (pass 41 raw): 0 Rotapro SPLs.
- Applied:
  - diameters_mm, burr_sizes_mm: same values, re-sourced to the BSC US ROTAPRO page ordering table (sources/pass63/values.csv).
  - crossing_profile_in, tip_profile_in, guide_compat, pulses_or_runs: blanked (sources/pass63/blank.csv; new blank step in build_master.py logs old value + source in conflicts_passes.json as pass63-blank-nonUS and removes the stale provenance entry).
- Not changed, flagged: guidewire_compat_in = 0.049…0.098 in comes from GUDID device_sizes typed "Guidewire Diameter" (mm) converted to inches; the numbers equal the burr diameters in inches. US FDA source, not the Console Guide.

## Fill
Before 957/1004 = 95.3% (N/A excluded, 59 N/A). After 953/1004 = 94.9%. Rows 80 -> 80.
