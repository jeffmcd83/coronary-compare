# Pass 66 — verification of Jeff's Pass 65 research notes (2026-12-23) — feature branch pass66-verified-notes + /preview/ only

Rules: exact-model official US FDA / manufacturer sources only; no AI summaries, third-party pages, PMC, or non-US docs.

## Item-by-item
1. RAYWATT FASTER OCT / Chouette (K260445): summary now live at https://www.accessdata.fda.gov/cdrh_docs/pdf26/K260445.pdf (12 PDF pages; summary pp.1-8). FILLED 6 blanks (see override.csv):
   - french_sizes = 1.7–2.6 Fr (catheter body external sheath, model dependent) — Table 2 p.4/8 (PDF p.8)
   - length_cm = 144 cm (insertable length) — Table 2 p.4/8 (PDF p.8)
   - guidewire_compat_in = 0.014 in — Device Description p.2/8 (PDF p.6); Table 2 p.4/8
   - sheath_compat_fr = 6 Fr guide catheter — Table 2 p.4/8 "Guide Catheter Compatibility 6 Fr"
   - modality = OCT (swept-source) — Device Description p.2/8
   - physiology_indices = No FFR measurement function — 6.1.1 p.5/8 (PDF p.9)
   - n_skus left blank: summary lists models "System : RV201, Catheter : CH-01, CH-02, CH-03, CH-04" (p.1/8, PDF p.5) but states no SKU count; the row lists 5 catalog numbers, so "4" would be an inference.
   - pullback_speed left blank: only "Pullback Range"/"Pullback Rate Accuracy" as test names; no speed.
2. Resolute Integrity (P110013): FDA PMA database page shows "Withdrawal Date 05/14/2026" (https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P110013). Label updated to Integrity BMS format. Crossing profile and max expansion: not in US IFU P110013S005c / M724130B001 Rev 1C nor SSED P110013B — remain blank.
3. OptiCross non-HD: K213593 (p.5) and K263759 (summary p.2/5, PDF p.6) say only "Available in 5F and 6F sizes"; no guide/sheath compatibility or guidewire size. BSC L10_BC10213 spec sheet says "Information contained herein is for distribution outside the U.S. only" (bostonscientific-international.com) — excluded. Both blanks remain.
4. ROTAPRO: IC-566001-AB remains excluded (non-US). No public US coronary ROTAPRO Advancer IFU / US IC catalogue found in library or one web check. 4 blanks remain.
5. Dragonfly OpStar pullback_speed: library holds only FDA 510(k)s K192019, K221257, K230411 (no pullback speed for OpStar; K221257 "60 mm/s" is the SpectraWAVE subject device) and an OUS spec sheet (pass21). Blank remains.
6. MINAMO blue / viola tip_load: K240387 and K261746 give no tip load; ASAHI US catalog K21246-B and MINAMO sellsheet give 0.5 gf for original MINAMO only (different model). Blank remains.
7. CrossFAST CFM60: K262817 gives no working length / ID / OD. Blanks remain.

## Counts
Filled 6, label updated 1, rows 82. Fill 94.7% (983/1038) -> 95.3% (989/1038), N/A (61) excluded. Blanks 55 -> 49.
