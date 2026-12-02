"""Read the two evaluation points used in the Reach lesson."""

import csv
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "artifacts" / "education_reach_200k_20261105_191839" / "learning-curve.csv"
LESSON_STEPS = (150000, 175000)


def main():
    with RECORD.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        rates = {}
        for row in rows:
            step = int(row["timesteps"])
            if step in LESSON_STEPS:
                if step in rates:
                    raise ValueError(f"Duplicate evaluation at step {step}")
                rates[step] = Decimal(row["eval_success_rate"])

    for step in LESSON_STEPS:
        print(f"{step}   {rates[step]:.0%}")


if __name__ == "__main__":
    main()
