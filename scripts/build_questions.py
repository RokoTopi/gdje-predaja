# Pretvori sva pitanja iz data/questions/*.csv u src/data/questions.json.
# Pokretanje iz glavne mape:  python3 scripts/build_questions.py
# Ako neko pitanje ima grešku, ispiše sve greške i izađe s kodom 1 (JSON se ne piše).

import csv
import json
import sys
from pathlib import Path

from validate_questions import validate_questions

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = ROOT / "data" / "questions"
OUTPUT = ROOT / "src" / "data" / "questions.json"


def read_csv_rows(path):
    # newline="" i utf-8 jer tako traži modul csv (zarezi u navodnicima, č ć š ž đ)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = []
    for path in sorted(QUESTIONS_DIR.glob("*.csv")):
        rows.extend(read_csv_rows(path))

    valid, errors = validate_questions(rows)
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        print(f"\n{len(errors)} grešaka, questions.json nije napravljen", file=sys.stderr)
        return 1

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(valid, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{len(valid)} pitanja -> {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
