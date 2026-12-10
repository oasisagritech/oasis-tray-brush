"""Hand-worked values, browser/Python agreement, allocation and summary checks."""
import contextlib
import csv
import io
import json
import random
import re
import shutil
import sys
import sys
import subprocess
from pathlib import Path
import unittest

import analyze
import trial

HERE = Path(__file__).parent

# Inputs in FIELDS order and results in METRICS order, worked out by hand.
CASES = [([46, 52, 1, 40, 5], [6, 2.5, 5]), ([50, 50, 0, 10, 0], [0, 0, 0]), ([60, 55, 3, 12, 10], [-5, 25, 10])]


def random_inputs(rng):
    inspected = rng.randint(1, 200)
    return [rng.uniform(0, 150), rng.uniform(0, 150), rng.randint(0, inspected), inspected, rng.randint(0, 30)]


class HandWorkedValues(unittest.TestCase):
    def test_cases(self):
        for values, expected in CASES:
            with self.subTest(values=values):
                result = analyze.calculate([float(v) for v in values])
                for got, want in zip(result, expected):
                    self.assertAlmostEqual(got, want, places=6)


@unittest.skipUnless(shutil.which("node"), "Node.js is needed to run the browser calculator")
class BrowserMatchesPython(unittest.TestCase):
    def test_calculator_agrees(self):
        page = (HERE / "calculator.html").read_text(encoding="utf-8")
        script = re.search(r"<script[^>]*>(.*?)</script>", page, re.S).group(1)
        code = script.split("const form")[0]
        rng = random.Random(7)
        inputs = [random_inputs(rng) for _ in range(300)]
        program = code + "\nconst inputs = " + json.dumps(inputs) + ";\nprocess.stdout.write(JSON.stringify(inputs.map(calculate)));"
        out = subprocess.run(["node", "-e", program], capture_output=True, text=True, check=True).stdout
        for values, js in zip(inputs, json.loads(out)):
            py = analyze.calculate([float(v) for v in values])
            for a, b in zip(py, js):
                self.assertAlmostEqual(a, b, places=9, msg=str(values))


class AllocationAndSummary(unittest.TestCase):
    def allocation(self, blocks, seed):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            trial.allocate(blocks, seed)
        return list(csv.DictReader(io.StringIO(buffer.getvalue())))

    def test_allocation_is_balanced_and_reproducible(self):
        rows = self.allocation(6, 11)
        self.assertEqual(rows, self.allocation(6, 11))
        self.assertEqual(len({r["unit_id"] for r in rows}), len(rows))
        for block in {r["block"] for r in rows}:
            arms = sorted(r["arm"] for r in rows if r["block"] == block)
            self.assertEqual(arms, sorted(list(trial.ARMS) * trial.REPEATS))

    def test_summary_interval_brackets_estimate(self):
        with (HERE / "synthetic-trial.csv").open(encoding="utf-8-sig", newline="") as source:
            results = trial.summarize(source, 2026)
        self.assertEqual([r[0] for r in results], list(trial.CONTRASTS))
        for label, blocks, estimate, low, high in results:
            self.assertGreaterEqual(blocks, 2)
            self.assertLessEqual(low, estimate + 1e-9, label)
            self.assertLessEqual(estimate, high + 1e-9, label)

    def test_missing_outcome_is_rejected(self):
        lines = (HERE / "synthetic-trial.csv").read_text(encoding="utf-8").splitlines()
        lines[1] = ",".join(lines[1].split(",")[:3] + [""])
        with self.assertRaises(ValueError):
            trial.summarize(io.StringIO("\n".join(lines)), 2026)

    def test_printed_summary_is_rounded(self):
        out = subprocess.run([sys.executable, str(HERE / "trial.py"), "summarize", str(HERE / "synthetic-trial.csv")],
                             capture_output=True, text=True, check=True).stdout
        self.assertNotRegex(out, r"e-1\d")
        self.assertNotRegex(out, r"\d\.\d{7,}")


if __name__ == "__main__":
    unittest.main()
