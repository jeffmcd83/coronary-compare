# Pass 65 — Resolute Integrity discontinued label (Jeff t84u, 2026-12-21) — feature branch + /preview/ only

Jeff (t84u): "Oh then ya if not for sale then ensure it's labeled or follows rules of others I. The classification". No "push live" → preview only.

Convention (STANDING_DECISIONS 2026-10-17, pass 28, Jeff decisions): discontinued rows are kept and marked DISCONTINUED in fda_submission:
- Integrity (BMS): "P030009 — DISCONTINUED: PMA withdrawn 2026-04-02; all 78 GUDID DIs Not in Commercial Distribution"
- MULTI-LINK 8 (BMS): "P020047 — DISCONTINUED: all 6 GUDID DIs Not in Commercial Distribution since 2018-07-21 (PMA not withdrawn)"
Applied via sources/pass28/override.csv. No DES row was previously labeled discontinued; no DES row other than Resolute Integrity has all its GUDID DIs Not in Commercial Distribution.

Resolute Integrity GUDID: raw/udi/Integrity.json brand "Resolute Integrity™", 96 DIs, all "Not in Commercial Distribution", end date 2026-04-13.

Change (sources/pass65/override.csv): fda_submission "P110013" → "P110013 — DISCONTINUED: all 96 GUDID DIs Not in Commercial Distribution since 2026-04-13". PMA P110013 withdrawal status not checked (no web); wording follows MULTI-LINK 8 minus the PMA clause.
Fill unchanged 94.7% (983/1038, 82 rows). Backups *.pre-pass65.*.
