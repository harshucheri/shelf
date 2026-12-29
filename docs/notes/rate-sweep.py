#!/usr/bin/env python3
"""Every rupee figure with a rate attached, so the writer classifies it before a push.

Three categories, and a card must say which one it is doing:
  1. PRINTED DOSE     - the maker prints the dose or interval; arithmetic on it is allowed,
                        and the card names the printed input.
  2. PRINTED PACK     - price over printed pack size (per 100 ml, per litre, per diaper,
                        per pair). Allowed: no assumption about use enters the number.
  3. ASSUMED HABIT    - the rate is the card's own (a spoon a day, twice a day, one load a
                        day, five touch-ups, ten nappies). No money total is allowed; the
                        card gives the pack price and pack size and says the running cost
                        follows use.

Usage: python3 docs/notes/rate-sweep.py            # list every hit
       python3 docs/notes/rate-sweep.py --habit      # only hits with no printed denominator
"""
import glob
import json
import re
import sys

RATE = re.compile(
    r"Rs\.?\s?[\d,.]+\s?(?:a|an|per|/|each)\s?"
    r"(?:wash|load|use|year|month|day|week|cycle|sheet|diaper|cuppa|cup|tablet|head|pair|"
    r"litre|liter|100 ?ml|hour|night|season|sachet|blade|cartridge|scoop|dose|change)",
    re.I,
)
HABIT = re.compile(
    r"(Rs\.?\s?[\d,.]+\s?(?:a|an|per|/|each)\s?(?:year|month|day|week|hour|night|season))"
    r"|(?:about|roughly|so|call it)\s+Rs\s?[\d,.]+\s+a\s+(?:year|month|day|week)",
    re.I,
)


def main() -> int:
    only_habit = "--habit" in sys.argv
    pat = HABIT if only_habit else RATE
    hits = 0
    for path in sorted(glob.glob("data/groups/*.json")):
        data = json.load(open(path, encoding="utf-8"))
        for cat in data.get("categories", []):
            for branch in cat.get("branches", []):
                fields = [(branch.get("slug", ""), k, v) for k, v in branch.items()
                          if isinstance(v, str) and k != "slug"]
                for pick in branch.get("picks", []):
                    fields += [(pick.get("brand", ""), k, v) for k, v in pick.items()
                               if isinstance(v, str)]
                for who, field, text in fields:
                    for sentence in re.split(r"(?<=[.!?])\s+", text):
                        if pat.search(sentence):
                            hits += 1
                            print(f"{path.split('/')[-1]} | {cat['slug']} | {who} | {field}\n    {sentence}")
    print(f"\n{hits} rate figures. Classify each one: printed dose, printed pack size, or assumed habit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
