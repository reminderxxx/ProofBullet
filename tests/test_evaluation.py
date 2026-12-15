import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from evaluation import review as r


class FixtureTests(unittest.TestCase):
    def test_cases(self):
        ids = {f"{lang}{n:02}" for lang in ("EN", "ZH") for n in range(1, 7)}
        self.assertEqual(len(r.CASES), len(ids))
        self.assertEqual({c["id"] for c in r.CASES}, ids)
        for c in r.CASES:
            with self.subTest(case=c["id"]):
                for field in ("notes", "role", "check", "revision", "draft"):
                    self.assertTrue(c[field].strip())
                self.assertNotEqual(c["revision"], c["draft"])
                self.assertEqual("metric" in c, "expected" in c)

    def test_example_page(self):
        self.assertEqual((r.ROOT / "comparisons.md").read_text(encoding="utf-8"), r.examples())

    def test_numeric_cases(self):
        cases = [c for c in r.CASES if "metric" in c]
        self.assertEqual(len(cases), 7)
        script = r.ROOT.parent / "scripts" / "change.py"
        for case in cases:
            with self.subTest(case=case["id"]):
                output = subprocess.check_output([sys.executable, str(script), *case["metric"]],
                                                 encoding="utf-8")
                self.assertEqual(output.strip(), case["expected"])


class ReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "run"
        self.csv = self.folder / "review.csv"
        r.prepare(self.folder, seed=42)
        with self.csv.open(encoding="utf-8-sig", newline="") as f:
            self.rows = list(csv.DictReader(f))
        for c, row in zip(r.CASES, self.rows):
            for col in r.SCORES:
                row[col] = str(int(row[col[0]] == c["revision"]))

    def save(self):
        with self.csv.open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(self.rows[0]))
            writer.writeheader()
            writer.writerows(self.rows)

    def test_blinding_and_unmasking(self):
        self.assertEqual(sum(row["A_facts"] == "1" for row in self.rows), 6)
        self.rows.reverse()
        self.save()
        result = r.summarize(self.folder)
        self.assertEqual(result["mode"], "calibration")
        self.assertEqual(result["pass_counts"]["draft"]["all"], 0)
        self.assertEqual(result["pass_counts"]["revision"]["all"], 12)

    def test_failed_dimension_blocks_pass(self):
        self.rows[0].update(A_facts="0", B_facts="0")
        self.save()
        totals = r.summarize(self.folder)["pass_counts"]["revision"]
        self.assertEqual(totals, dict(clarity=12, ownership=12, facts=11, all=11))

    def test_no_automatic_scores(self):
        with self.assertRaises(ValueError):
            r.summarize(self.folder)

    def test_invalid_scores(self):
        for value in ("2", "-1", "yes", "0.5"):
            self.rows[0]["A_facts"] = value
            self.save()
            with self.assertRaises(ValueError):
                r.summarize(self.folder)

    def test_changed_candidate(self):
        self.rows[0]["B"] += "!"
        self.save()
        with self.assertRaises(ValueError):
            r.summarize(self.folder)

    def test_missing_or_duplicate(self):
        self.rows.pop()
        self.save()
        with self.assertRaises(ValueError):
            r.summarize(self.folder)
        self.rows.append(self.rows[0])
        self.save()
        with self.assertRaises(ValueError):
            r.summarize(self.folder)

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            r.prepare(self.folder)

    def test_custom_pairs(self):
        path = self.root / "pairs.json"
        path.write_text("{}", encoding="utf-8")
        with self.assertRaises(ValueError):
            r.prepare(self.root / "custom", path)
        pairs = {c["id"]: ["=1+1", "line one,\nline two"] for c in r.CASES}
        path.write_text(json.dumps(pairs), encoding="utf-8")
        out = self.root / "custom"
        r.prepare(out, path, seed=4)
        with (out / "review.csv").open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            self.assertEqual({row["A"], row["B"]}, {"'=1+1", "line one,\nline two"})
        self.assertEqual(json.loads((out / "key.json").read_text())["mode"], "custom")


if __name__ == "__main__":
    unittest.main()
