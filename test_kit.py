"""Check the example, malformed input, missing units and blocked contrasts."""
import csv
import io
from pathlib import Path
import unittest

import analyze
import trial


class KitTests(unittest.TestCase):
    def test_example(self):
        with Path(__file__).with_name("example.csv").open(newline="") as source:
            result = list(csv.DictReader(io.StringIO(analyze.analyze(source))))
        for name, expected in zip(analyze.METRICS, [6, 2.5, 5]):
            self.assertAlmostEqual(float(result[0][name]), expected, places=7)

    def test_bad_data(self):
        def check(*rows):
            contents = io.StringIO()
            writer = csv.writer(contents)
            writer.writerow(["record_id", *analyze.FIELDS])
            writer.writerows(rows)
            contents.seek(0)
            with self.assertRaises(ValueError):
                analyze.analyze(contents)
        good = ["sample", *[46, 52, 1, 40, 5]]
        check(good, good)
        check(["sample", "nan", *good[2:]])
        check(["sample", *[1, 2, 5, 3, 1]])
        check(good[:-1])
        check()

    def test_complete_blocks(self):
        data = io.StringIO()
        writer = csv.writer(data)
        writer.writerow(["block", "unit_id", "arm", "outcome"])
        rows = [(b, f"{b}-{a}-{r}", a, i) for b in range(3)
                for i, a in enumerate(trial.ARMS) for r in range(trial.REPEATS)]
        writer.writerows(rows)
        data.seek(0)
        for label, n, estimate, lower, upper in trial.summarize(data, 9):
            expected = sum(i*w for i, w in enumerate(trial.CONTRASTS[label]))
            self.assertEqual((n, estimate, lower, upper), (3, expected, expected, expected))
        lines = data.getvalue().splitlines()
        with self.assertRaises(ValueError):
            trial.summarize(io.StringIO("\n".join(lines[:-1])), 9)


if __name__ == "__main__":
    unittest.main()
