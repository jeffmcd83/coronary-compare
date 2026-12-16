# HANDOFF — Coronary Products and Accessories guide
Live: https://ci.cardiocrossreference.com  ·  Written 2026-10-14 (domain updated 2026-12-06)

## STANDING DEPLOYMENT RULE (Jeff, 2026-12-07)

> STANDING DEPLOYMENT RULE (ALL 5 REPOS: crm, ep, coronary, structural, endovascular):
> - Never push or merge changes directly to `main` (live) unless I explicitly say "push live" or "merge to main" in that turn.
> - Always stage code, rule, and data updates on a feature branch or `/preview/` first, summarize the exact changes and row counts, and wait for my explicit go-ahead before deploying to production.
> - Record this rule in `HANDOFF.md` across all five repositories.

- This rule wins over any older note in this file or in release scripts that allows going live without Jeff's explicit "push live" / "merge to main".

## How it's built
- **Source data:** this repo (`/workspace/coronary-specs`): verified CSVs, `sources/`, `FILL_LOG.md`, `SOURCES.md`, `STANDING_DECISIONS.md`, `provenance.json`.
- **Build:** `python3 build_master.py && python3 app/build.py` writes the preview build to `site/preview/` (index.html, data/, sw.js, manifest.webmanifest).
- **Hosting:** Cloudflare at https://ci.cardiocrossreference.com (custom domain). The built site lives in `site/` on `master` and is published by `git subtree split --prefix site` to `gh-pages` (root = live, `/preview/` = preview). Cross-guide links always use the cardiocrossreference.com URLs in `/workspace/guides.json` — never github.io. GitHub Pages at jeffmcd83.github.io/coronary-compare/ is the old host. This repo has no `main` branch (default is `master`).
- **Offline:** `site/sw.js` (cache `cor-live-…`, network-first with cache fallback) + `site/manifest.webmanifest`.

## Data rules
Verified sources only, naming the exact model/catalog number; every value links to its source; blanks stay blank; conflicts are logged, never overwritten. See STANDING_DECISIONS.md.

## How it's updated (deploy safety)
- `./publish.sh NN` — build preview, run `tools/site_gate.py site "" preview/` (headless Chrome smoke test of live + preview). Failure/crash => exit before commit/push.
- `./release.sh TAG` — promote preview to root (live), then the same gate; on failure do not push (`git checkout -- site`). After a pass: commit, tag, then `git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2`.
- Root releases need Jeff's OK (preview first).

## How to roll back
See ROLLBACK.md. Tag `stable` = last known-good live state (2026-10-14).

## Backups
Off-box backup of working files (CSVs, scripts, logs, STANDING_DECISIONS, PDF manifest): private repo `jeffmcd83/device-guides-backup`, refreshed by `bash /workspace/backup_guides.sh`.

## If the bot is gone
The site keeps serving as-is from Cloudflare (and, until that project is connected, from GitHub Pages). To maintain: clone this repo, restore working files from the backup repo into `/workspace/`, run the build + gate commands above (needs Python 3, openpyxl, playwright + Chrome).

## Weekly recall / new-model refresh (Wednesdays ~9:00 AM ET)
- Recalls: `python3 recalls.py live sources/passNN/raw/recall_pool.json.gz` (pass-40 rules); optional historical sweep: run `recalls.py match` on a device/enforcement pool (see sources/pass43). Regenerate coronary-recalls-by-supplier.csv from coronary-recalls.csv.
- Caution (pass 49): `recalls.py match` on a pool with 0 matches truncates coronary-recalls.csv then crashes (IndexError) — always back up and restore coronary-recalls.csv + raw/recall_dropped.json around enforcement sweeps.
- New models: sources/pass46/newmodels.py (openFDA PMA/510(k) by guide PMAs, product codes, reprocessors) + AccessGUDID daily/weekly delta XMLs via gudid_delta.py.
- Last run: Pass 61 (2026-12-07, Jeff request): QC + gap-fill; 27 broken openFDA GUDID links fixed (™/® in query), Orsiro dead brochure link re-pointed; no new values; fill 90.1% unchanged; /preview/ only. Previous: Pass 60 (2026-11-26): gap-fill research no-op; fill 90.1% unchanged (925/1027; 77 rows); /preview/ only. RAYWATT summary still unposted (OEM web specs found, Jeff decision). Previous: Pass 59 (2026-11-25): Jeff-approved RAYWATT FASTER OCT / Chouette K260445 row added (Imaging & physiology, own RAYWATT column; specs blank); fill 90.9% → 90.1% (925/1027; 77 rows); /preview/ only. Previous: Pass 58 (2026-11-25): weekly recall & new-model refresh; no new recalls (110), fill 90.9% unchanged; RAYWATT row not yet added; /preview/ only. Previous: Pass 57 (2026-11-23): gap-fill research no-op; fill 90.9% unchanged; /preview/ only. GUDID deltas 11-19/11-20 parsed, nothing for guide rows. Previous: Pass 56 (2026-11-19): gap-fill research no-op; fill 90.9% unchanged; /preview/ only. PendraCare Climber now 5+ 6F DIs in GUDID (row candidate still pending). Previous: Pass 55 (2026-11-18): weekly recall & new-model refresh no-op; recalls 110→110, no new models, fill 90.9%; /preview/ only. Previous: Pass 54 (2026-11-16): gap-fill research no-op; fill 90.9% unchanged; /preview/ only. New open item: PendraCare Climber/Primum guiding catheter (K250972) new-row candidate. Previous: Pass 53 (2026-11-12): gap-fill research no-op; fill 90.9% unchanged; /preview/ only. New open item: OpStar pullback_speed (OPTIS system manual) — Jeff decision. Previous: Pass 52 (2026-11-11): weekly recall & new-model refresh no-op; recalls 110→110, no new models, fill 90.9%; /preview/ only. Previous: Pass 51 (2026-11-09): gap-fill research no-op; fill 90.9% unchanged; /preview/ only. Watch: CFM60 still not in AccessGUDID (dims unpublished). Open for Jeff: Euphora K261759 submission; balloon new-row candidates (FILL_LOG pass 51). Previous: Pass 50 (2026-11-05) gap-fill no-op; Pass 49 (2026-11-04): no new recalls (110), no new models.
- Previous: Pass 46 (2026-10-28): no new recalls (110), no new models. Watch: K260168 Skycade Small Diameter Core Wire (DQX) — re-check indication when the 510(k) summary posts.

## Status 2026-12-07 (pass 62, v1.28)
Live root = v1.28 · pass 62 (sw cache cor-live-1930a842-v1.28); /preview/ = pass 62. Jeff's 2026-12-07 decisions applied (see STANDING_DECISIONS, sources/pass62/RESEARCH.md). N/A cells live in sources/passNN/na_cells.csv (model,field,reason) — build.py emits row._na; fill.py excludes them. Rollback: git checkout v1.27 -- site/data site/index.html site/sw.js, commit, subtree-push gh-pages.

## 2026-12-07 v1.29 — Cross-guide layout + legal footer (Jeff, UI only; data = pass 62 unchanged)
- **Shared block** `<!-- XG-SHARED:BEGIN v1 (2026-12-07) … XG-SHARED:END -->` is byte-identical in all five guides (CRM, EP, Coronary, Structural Heart, Endovascular). It holds: full-width layout CSS (`main` width/max-width 100%, page padding 14px, 6px at ≤700px; `body{overflow-x:hidden}`; table wrapper `.xg-tw` overflow-x auto; sticky first Attribute column; device columns min-width 240px), the legal footer ("Catalog Verified: December 2026", Terms of Use, Privacy Policy, © line, Disclaimer), and the Terms of Use / Privacy Policy `<dialog>` modals (Esc, Close button, focus returns to the link, `#terms` / `#privacy` deep links). Edit it in all five repos together (master copy: `/workspace/xguide-layout/shared/xg_shared.html`, re-inject with `/workspace/xguide-layout/reinject.py`).
- **`FEATURES.altViews:false`** = one full-width Table view only: the View dropdown is hidden and Compact/Stacked are not reachable (old `&v=c|s` links fall back to Table); all Compact/Stacked code is kept. Flip to `true` in the source template, rebuild, release to restore the dropdown and the old phone default (Compact <600px).
- No device data, dropdown options or filter logic changed.
- Coronary: flag `const FEATURES={altViews:false};` at the top of the main script in `app/template.html` (line 140). The comparison table now sits in `<main class="xg-main"><div id="m" class="xg-tw">` (the `#m` id stays on the scroller); table min-width uses 240px per device column while altViews is off. Released straight to root on Jeff's cross-guide request (preview = root = pass 62).
- Rollback: see ROLLBACK.md (v1.29 entry).

## 2026-12-07 — Privacy Policy wording softened (Jeff: "Yes soften.")
- Shared block (all five guides, identical) Privacy Policy updated to be accurate today: the sites currently have no accounts or logins and collect no personal data, set no cookies, and use only privacy-friendly, cookie-free performance analytics (Cloudflare Web Analytics). Future accounts/team access would collect only minimal account/subscription data (e.g. email). Unchanged: no patient PHI/HIPAA data; does not sell personal information. Terms of Use and footer text unchanged.
- Source of the block: `/workspace/xguide-layout/shared/xg_shared.html` → `python3 /workspace/xguide-layout/reinject.py`. Previous block backup: `/workspace/xguide-layout/shared/xg_shared.pre-softprivacy.html`.

## 2026-12-08 — LIVE: hide Cloudflare `wrangler.jsonc` and `.gitignore` from https://ci.cardiocrossreference.com (Jeff approved with "push live")
- **Status:** LIVE since 2026-12-08 (Jeff: "Push live the staged `ai/hide-wrangler` changes (`site/.assetsignore`) for Coronary and Structural Heart..."). master `bcc9505` (fast-forward from the feature branch); gh-pages `d6b89c3` (subtree split of `site/`, fast-forward from `7561e1f`, no force, publish.sh not run).
- **Why these files are public:** Cloudflare Workers Builds generates `wrangler.jsonc` (`assets.directory = "."`) and a wrangler `.gitignore` into the assets directory at build time. Neither is in this repo. The live branch is **gh-pages**, which is the subtree of `site/` on master (`publish.sh`: `git subtree split --prefix site` -> gh-pages; force push). The master branch's Workers build reports "failure".
- **Mechanism:** new file `site/.assetsignore` (the served root). wrangler skips files matching it when it uploads assets, including the generated ones. Content: `wrangler.jsonc`, `wrangler.json`, `wrangler.toml`, `.gitignore`. No UI file is listed (index.html, data/, sw.js, manifest.webmanifest, favicon.svg, icons/, preview/).
- **`.gitignore`:** same mechanism (Cloudflare-generated, served at /.gitignore), so it is included. Harmless: it is not in the repo, and the UI does not fetch it.
- **Local test (wrangler 4.171, `wrangler dev`, served dir = site/ + the generated wrangler.jsonc/.gitignore):** without .assetsignore, /wrangler.jsonc and /.gitignore return 200. With it, both return 404, while /, data JSON, sw.js, manifest and /preview/ return 200. A headless Chrome render shows the table with no page errors.
- **No Cloudflare branch preview:** branch builds on these projects report "failure", and there is no preview URL.
- **To go live on "push live":** merge `ai/hide-wrangler` into master (no force), then publish `site/` to gh-pages with the normal subtree step (`git subtree split --prefix site -b g2; git push origin g2:gh-pages`), which must not use `publish.sh`'s force option or rebuild/refresh data. Then wait for the Workers build on gh-pages and verify /wrangler.jsonc and /.gitignore return 404 and the UI loads.
- **Rollback:** remove `site/.assetsignore` (and its copy on gh-pages via the same subtree step). The config files become public again on the next deploy.
- **Live verification (2026-12-08, after the Cloudflare Workers build on gh-pages succeeded):** /wrangler.jsonc 404, /.gitignore 404, /.assetsignore 404, /HANDOFF.md 404; / 200, /data/core.json 200, /sw.js 200, /manifest.webmanifest 200, /preview/ 200. Headless Chrome: table renders, no page errors.

## Status 2026-12-16 (pass 63, /preview/ only)
/preview/ = pass 63 (ROTAPRO non-US Console Guide citations fixed: 2 cells re-sourced to BSC US ROTAPRO page, 4 blanked; fill 95.3% -> 94.9%). Live root unchanged (v1.30 UI, data pass 62, gh-pages d6b89c3). Not released; needs Jeff's explicit "push live".

## Status 2026-12-16 — LIVE v1.31 = pass 63 + 63b (Jeff, own chat: "It's compatible with rotawire floppy and extra support. and push live.")
Pass 63b: ROTAPRO guidewire_compat_in -> "ROTAWIRE Drive Floppy; ROTAWIRE Drive Extra Support" (BSC US ROTAPRO page; old GUDID burr-diameter value logged as superseded). Preview tag preview-pass63b (master 43e8d31). Release v1.31 via release.sh: root sw cache cor-live-3ee6fec1-v1.31; root data = preview pass 63. Rollback: git checkout d6b89c3 -- site (previous live root, v1.30 / data pass 62), commit, subtree-push gh-pages.
