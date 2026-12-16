# Pass 63b — ROTAPRO guidewire_compat_in -> RotaWire (Jeff confirmed 2026-12-16, "push live") — preview then release v1.31

Jeff (own chat, 2026-12-16): "It's compatible with rotawire floppy and extra support. and push live." Jeff's screenshot is a non-OEM summary page; not cited.

Source search (low usage):
1. Saved BSC US ROTAPRO page sources/pass13/docs/rotapro-bsc-us-page.html (canonical https://www.bostonscientific.com/us/en/healthcare-professionals/products/atherectomy-systems/rotapro-rotational-atherectomy-system/fp00000337.html): FOUND.
   - Product specifications > Guidewires: "Designed for use with ROTAPRO Rotational Atherectomy System, the ROTAWIRE Drive Guidewires provide two types of support depending on procedure requirements."
   - ROTAWIRE DRIVE tab, "Two different wire profiles provide the support you need": "ROTAWIRE Drive Floppy ...", "ROTAWIRE Drive Extra Support ..."; "Both wires 330cm total length"; "Both wires 0.009" body with 0.014" Spring Tip Diameter".
   - Ordering information > ROTAWIRE Drive Guidewire: H749 3946300 5 ROTAWIRE Drive Extra Support Guide Wire with WireClip Torquer; H749 3946200 5 ROTAWIRE Drive Floppy Guide Wire with WireClip Torquer; columns Spring Tip Diameter 0.009 inch, Maximum Diameter 0.014 inch.
2. K220962 (library): mentions "a guidewire" only; no RotaWire.
3. Library search ROTAWIRE / "Drive Floppy": 0 hits.
No fetch needed.

Value set: "ROTAWIRE Drive Floppy; ROTAWIRE Drive Extra Support" (OEM names, which include "Drive"). Dimensions left out because the same page labels them inconsistently (text: 0.009 in body / 0.014 in spring tip; table: Spring Tip Diameter 0.009 in / Maximum Diameter 0.014 in).
Applied via sources/pass63b/override.csv. Old value "0.049, 0.059, 0.069, 0.079, 0.085, 0.089, 0.094, 0.098 in" (GUDID "Guidewire Diameter" = burr diameters) logged as superseded in conflicts_passes.json (pass63b-override), "Jeff confirmed 2026-12-16". build_master.py override step now uses an optional per-row resolution column.
Fill unchanged 94.9% (953/1004, N/A excluded). Backups: *.pre-pass63b.*.
