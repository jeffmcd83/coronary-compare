# Pass 64 — fill pass from Jeff's 2026-12-20 Drive upload (staged by Grok Bot at /workspace/drive-staging-2026-12-21/coronary/) — Mon 2026-12-21 — staged on feature branch only

Scope: the 11 brand-new Coronary PDFs only. No Drive re-scan, no downloads, no web search, cardio-sources not touched.
Document identity checked from PDF text (not filenames); md5 in pdf_md5.txt (none identical to an existing coronary-specs / cardio-sources PDF).

| # | File | Identity from text | US? | Result |
|---|------|--------------------|-----|--------|
| 1 | 51218033-01B_PI_ROTAPRO_eIFU_EN_s.pdf | BSC "Peripheral ROTAPRO Rotational Atherectomy Device" IFU 51218033-01B (2022-09) | US (Federal law USA) but PERIPHERAL | Not usable for coronary ROTAPRO (different device; mentions "Peripheral RotaWire") |
| 2 | 51569590-01A_PI_ROTAPRO_eIFU_EN_s.pdf | BSC "Peripheral ROTAPRO" IFU 51569590-01A (2023-02) | US but PERIPHERAL | Not usable for coronary ROTAPRO |
| 3 | 51462559-01A_ROTAPRO_UMAN_ML_s.pdf | BSC ROTAPRO Console User's Manual 51462559-01A, multilingual; English = PDF pp.2-23 (es starts p.24) | US (Federal law USA; US tech support) | No ROTAPRO gap values: rpm is the console display range 0-250000 RPM only, with note "refer to the Advancer Directions for Use for recommended treatment ranges"; no burr inch / guide ID; 0 hits for ROTAWIRE in all 648 pp. |
| 4 | All-ASAHI-Product_K21246_B_LC_1.0.pdf | Asahi Intecc USA "All ASAHI Product" catalog K21246 Rev B (2021), already cited by ASAHI rows | US (ASAHI INTECC USA, INC.) | Already the cited source; no MINAMO blue/viola, no SION blue PLUS (2021 catalog), so no tip_load fills |
| 5 | Asahi-12746-Minamo-Sellsheet-FINAL-web.pdf | ASAHI MINAMO (original) sellsheet K19239_B (2019); catalogs AH14R026S/J/P, AH14R326S/J/P; tip load 0.5 gf | US (asahi-intecc-us.com) | Original MINAMO is not MINAMO blue (AH14R0x6B...) / MINAMO viola (AH14R0x6V...); sibling, not used |
| 6 | nc-euphora-brochure-en.pdf | Medtronic NC Euphora brochure UC201704025a EN (2025) | US ("For distribution in the USA only") | Only open blank crossing_profile_in: no crossing-profile number; only lesion entry 0.015 in (= tip_profile_in, already filled). MGCID 1.42/1.68 mm is guide_compat, not a Balloon display attribute |
| 7 | nc-euphora-barcodes-info-sheet.pdf | Medtronic NC Euphora Barcodes Sheet UC201704040EN (8/17) | US | Ordering/GTIN only; no crossing profile |
| 8 | P110013S005c.pdf | Medtronic "Resolute Integrity Zotarolimus-Eluting Coronary Stent System" IFU | US | Resolute Integrity DES has no row (guide has BMS Integrity and DES Resolute Onyx); new-row candidate for Jeff; nothing applied |
| 9 | PN-62185-Rev-F-Shockwave-C2-Coronary-IVL-Catheter-IFU-US.pdf | Shockwave C2 Coronary IVL Catheter IFU LBL 63927 Rev F (May 2023) | US | Original Shockwave C2 has no row (guide: C2+, C2 Aero, C2 Aero Fly); new-row candidate; not copied to siblings |
| 10 | PN-62185-Rev-G_Shockwave-C2-IVL-Catheter-IFU-US.pdf | Shockwave C2 IFU LBL 63927 Rev G (November 2025) | US | Same as #9; Rev F and G differ (Rev G adds content such as demographics tables); specs checked identical (6F guide; folded 0.044/0.045/0.047) |
| 11 | PN-64192-Rev-D-Shockwave-C2-Plus-Coronary-IVL-Catheter-IFU-US.pdf | Shockwave C2+ Coronary IVL Catheter IFU PN 64192 Rev D / LBL 64191 Rev E (November 2025) | US | Re-sourced crossing_profile_in (p.6 Folded Balloon Diameters) and guide_compat (p.1) from the Tech Sheet brochure to this IFU; values identical. tip_profile_in: no tip number (confirmed legacy gap). french_sizes: not stated |

ROTAPRO guidewire_compat_in: none of the ROTAPRO documents names ROTAWIRE Drive Floppy / Extra Support for coronary ROTAPRO, so the BSC US ROTAPRO page citation stays; the internal remark is left as is (cleanup remains an optional offer to Jeff).

Applied: sources/pass64/values.csv (2 re-sources). Filled 0, re-sourced 2, conflicts 0, rows added 0.
Fill 953/1004 = 94.9% before and after (N/A excluded, 59 N/A). Rows 80.
