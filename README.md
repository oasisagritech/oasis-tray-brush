# Tray Brush

**Concept (TRL 2)** · Tray response calculation: software checked on synthetic data only ([checks and limits](SOFTWARE-EVIDENCE.md)). No physical build, real data or field trial yet.

A height-adjustable hand bar applies a counted number of passes over a plug tray. A ruler, a stem gauge and a tally of damaged plants let a nursery judge the tradeoff before motorising the bar.

**Can a nursery shorten stretched tomato plugs without increasing the share it must discard?** [Product page](https://oasisagritech.org/products/tray-brush/) · [Study page](https://oasisagritech.org/studies/plant-senses/tray-brush/) · [Research programme](https://oasisagritech.org/studies/plant-senses/)

## Current evidence

Research instrument concept with an offline analysis tool tested on synthetic records. Hardware calibration, plant observations and independent field trials are pending. The fixture values demonstrate the calculations.

## Assemble the first bench

Seedling height change per tray, delivered passes and the share of inspected plugs with visible damage. Select the components in [parts.csv](parts.csv). Arrange them as described below. Obtain local quotations and agree access to the reference before purchasing components.

Mount the roller between two rails. Set clearance on an empty tray, then test on spare plants. Define one pass as one traverse in either direction. Compare the operator tally to a filmed count over three runs of 20 passes. Two observers independently grade leaf tears and bent or broken stems using the same photo guide.

## Run a measurement

Python 3.9 or later, standard library only. From this folder run

```sh
python -m unittest -v
python analyze.py example.csv
python trial.py allocate --blocks 8 --seed 29173
python trial.py summarize synthetic-trial.csv
```

Copy the example header into a fresh CSV. Heights are tray means of the same tagged plants. Enter whole-number counts for the independent tray. Include zero passes for untreated trays. Each record needs a unique ID. The script rejects missing or invalid measurements and writes the complete result to standard output. Preserve the original CSV and redirect the output to a different file if desired.

## Start a trial

Save the allocation output to a fresh file before applying treatments. Keep its seed with the protocol. Record raw observations in [field-log.csv](field-log.csv). Use the allocation's outcome column for one endpoint per experimental unit. Day-7 minus baseline mean height in mm per tray.

The summary command reports prespecified contrasts of within-block means and percentile intervals from 5,000 whole-block bootstrap samples. It requires the planned allocation in every block. Few blocks give imprecise intervals. Review missing units and report attrition separately before choosing an appropriate missing-data analysis. The synthetic trial exists to exercise this workflow.

## Study and references

[Study protocol](STUDY.md) · [Annotated research basis](RESEARCH.md) · [Bibliography CSV](references.csv)

## Interpretation

Lower height alone cannot establish higher stem strength, transplant survival or field yield.

## Cite

Haddad H. (2026). Tray Brush v0.3.0 [Software]. Oasis Agritech. https://doi.org/10.5281/zenodo.25072111

This DOI always resolves to the latest archived version.

## Use of AI

Much of this repository (code, designs and documentation) was produced with generative AI tools, including Anthropic's Claude, OpenAI Codex and Google Gemini, under the direction of the author. Check anything here before you rely on it. See [AI-USE.md](.github/AI-USE.md) and [how generative AI was used](https://oasisagritech.org/pricing/#ai).

## Licensing

- Software: MIT, see [LICENSE](LICENSE).
- Hardware design (the parts list in [parts.csv](parts.csv)): CERN Open Hardware Licence Version 2, Permissive (CERN-OHL-P-2.0), see [LICENSE-HARDWARE.txt](LICENSE-HARDWARE.txt).
- Documentation and example data (this README, the study, research notes and CSV examples): Creative Commons Attribution 4.0 (CC BY 4.0), see [LICENSE-DOCS.txt](LICENSE-DOCS.txt).

Third-party publications retain their own rights.

The [`LICENSES/`](LICENSES/) folder and [`REUSE.toml`](REUSE.toml) record which licence covers each file, in the machine-readable [REUSE](https://reuse.software/) format. Security problems: see [SECURITY.md](.github/SECURITY.md). Contributions: see [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## 3D-printable parts

OpenSCAD source and STL files are in [`hardware/3d/`](hardware/3d/). [Turn them in 3D](https://oasisagritech.org/designs/tray-brush/). CAD only: not yet sliced, printed or fit-checked.

[`okh.toml`](okh.toml) lists where the parts list, build instructions and design files are, in the machine-readable Open Know-How format, so that open hardware search engines and reviewers (for example under DIN SPEC 3105) can find them.
