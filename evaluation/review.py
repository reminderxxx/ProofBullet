"""Prepare paired review sheets and summarize human judgments offline."""
import argparse
import csv
import hashlib
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
DIMENSIONS = ("facts", "ownership", "clarity")
FIELDS = ("id", "role", "notes", "check", "A", "B")
SCORES = [f"{side}_{dim}" for side in "AB" for dim in DIMENSIONS]


def examples():
    lines = ["# Paired examples · 改写对照", "",
             "[Review guide · 评测指南](README.md)", "",
             "These fictional pairs are written for calibration. They do not measure model performance.",
             "以下为人工评测练习用的虚构对照稿，未经过真人评分。", ""]
    for c in CASES:
        lines.extend([f"## {c['id']} · {c['role']}", "",
                      c["notes"], "", "**Draft · 待纠错**", "", "> " + c["draft"], "",
                      "**Revision · 参考改写**", "", "> " + c["revision"], "",
                      "**Check · 核对依据**", "", c["check"], ""])
    return "\n".join(lines)


def load_pairs(path):
    if path is None:
        return {c["id"]: [c["draft"], c["revision"]] for c in CASES}
    pairs = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(pairs, dict) or set(pairs) != {c["id"] for c in CASES}:
        raise ValueError("Supply exactly one pair for every case ID")
    for k, pair in pairs.items():
        if (not isinstance(pair, list) or len(pair) != 2 or
                any(not isinstance(v, str) or not v.strip() for v in pair)):
            raise ValueError(f"{k} needs two nonempty strings")
    return pairs


def safe_cell(value):
    # Prevent pasted model output from opening as a spreadsheet formula.
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value


def digest(row):
    data = json.dumps([row[k].replace("\r\n", "\n") for k in FIELDS], ensure_ascii=False)
    return hashlib.sha256(data.encode()).hexdigest()


def prepare(folder, source=None, seed=None):
    pairs = load_pairs(source)
    rng = random.Random(seed) if seed is not None else random.SystemRandom()
    positions = [0, 1] * (len(CASES) // 2)
    rng.shuffle(positions)
    key = {"mode": "custom" if source else "calibration", "rows": {}}
    rows = []
    for c, a in zip(CASES, positions):
        pair = pairs[c["id"]]
        row = {k: c[k] for k in FIELDS[:4]}
        row.update(A=safe_cell(pair[a]), B=safe_cell(pair[1-a]))
        key["rows"][c["id"]] = {"a": a, "digest": digest(row)}
        rows.append(row)
    folder.mkdir(parents=True, exist_ok=False)
    with (folder / "review.csv").open("x", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=[*FIELDS, *SCORES, "comment"])
        writer.writeheader()
        writer.writerows(rows)
    (folder / "key.json").write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8")


def summarize(folder):
    key = json.loads((folder / "key.json").read_text(encoding="utf-8"))
    expected = {c["id"] for c in CASES}
    if set(key["rows"]) != expected or key["mode"] not in ("custom", "calibration"):
        raise ValueError("Invalid review key")
    labels = ("draft", "revision") if key["mode"] == "calibration" else ("first", "second")
    counts = {label: dict.fromkeys([*DIMENSIONS, "all"], 0) for label in labels}
    seen = set()
    with (folder / "review.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != [*FIELDS, *SCORES, "comment"]:
            raise ValueError("Keep the original CSV headers")
        for row in reader:
            k = row["id"]
            if k in seen or k not in expected or None in row or None in row.values():
                raise ValueError(f"Invalid or repeated row {k}")
            seen.add(k)
            mapping = key["rows"][k]
            if mapping["a"] not in (0, 1) or digest(row) != mapping["digest"]:
                raise ValueError(f"Original fields or key changed for {k}")
            if any(row[col] not in ("0", "1") for col in SCORES):
                raise ValueError(f"Complete all six scores for {k} with 0 or 1")
            for side, idx in (("A", mapping["a"]), ("B", 1 - mapping["a"])):
                scores = [int(row[f"{side}_{d}"]) for d in DIMENSIONS]
                for dim, value in zip((*DIMENSIONS, "all"), (*scores, all(scores))):
                    counts[labels[idx]][dim] += value
    if seen != expected:
        raise ValueError("Missing rows in review.csv")
    return {"mode": key["mode"], "cases": len(seen), "pass_counts": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    new = subs.add_parser("prepare")
    new.add_argument("folder", type=Path)
    new.add_argument("--pairs", type=Path, help="JSON mapping of case IDs to two outputs")
    new.add_argument("--seed", type=int)
    subs.add_parser("score").add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            prepare(args.folder, args.pairs, args.seed)
            print(args.folder / "review.csv")
        else:
            print(json.dumps(summarize(args.folder), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
