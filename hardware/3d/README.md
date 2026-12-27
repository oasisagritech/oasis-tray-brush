# Tray Brush: 3D-printable parts

Height-adjustable end carriages for the brushing bar. Two carriages ride on the tray side rails; move the 12 mm bar in 2.5 mm steps (15 mm travel) with an M3 pin and record the hole used.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `tray-brush.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/carriage-left.stl` | 60 × 26 × 60 | 19.8 | 16.7 | 16% |
| `stl/carriage-right.stl` | 60 × 26 × 60 | 19.8 | 16.7 | 16% |
| `stl/slider-a.stl` | 13.4 × 24 × 24 | 4.7 | 4.6 | 2% |
| `stl/slider-b.stl` | 13.4 × 24 × 24 | 4.7 | 4.6 | 2% |
| **All** | | 48.9 | 42.4 | 13% |

**Revision 3 (2026-12-18).** Carriages: softened base and tower, pointed windows in the tower cheeks below the pin columns, a pocket under the slider channel and a chamfered channel roof (8 mm bridge instead of 14 mm). Sliders: rounded top edges and a chamfered bed edge. Hole sizes and positions, seats, fits and overall sizes are unchanged (checked with `parts_check.json` and the shared checker); about 13% less plastic overall. Status is unchanged: CAD only, not sliced or printed.

## Printing

- Stage 1, bench and demo: PLA+, indoors only. It softens at about 55–60 °C: never outdoors or in a barn, and never left in a parked vehicle or closed trunk in a warm climate.
- Stage 2, field trial, once the geometry is settled: ASA for sun and barns, or PETG for shade. Set `material_profile` to `ASA_FIELD` or `PETG_FIELD` and export again; the STL files are `PLA_BENCH`.
- Guide: https://oasisagritech.org/designs/print-guide/

3D view: https://oasisagritech.org/designs/tray-brush/

Licence: CERN-OHL-P-2.0 (hardware).
