# Tray Brush · software checks

15 December 2026 · Stage: Concept (TRL 2). These are software checks on synthetic data, not a hardware or field result.

**Tested function** — Tray response calculation. All inputs are synthetic.

## Result

9 automated tests passed. The example gave 6 mm growth, 2.5% injury and five passes. The browser calculation and Python agreed on 300 generated inputs. Allocation and the separate blocked trial summary ran from the command line.

## Repeat the run

Run from this project directory using Python 3.13 and pytest. Use NumPy for sensor models and signal simulations, Pillow for AquaGreen, Node.js for browser parity and Drumline, and a C++17 compiler for firmware replay. The combined package includes the tested versions.

```
python -m pytest -q
python analyze.py example.csv
python trial.py allocate --seed 2026
python trial.py summarize synthetic-trial.csv
```

## Evidence still needed

Check brush clearance, delivered passes and injury in a nursery.

Base revision before this release: [79f5fb9134](https://github.com/oasisagritech/oasis-tray-brush/commit/79f5fb9134175a202ab4de53f826badbc8efc55a). See [test log](software-evidence/run.txt).
