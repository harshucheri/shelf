#!/usr/bin/env python3
"""Print the shelf's counts: what was examined, what was carded, what was culled.

The rescan number that matters is not how many cards exist but how many products
were examined, how many branches were answered, and how many products were culled
with a reason. Run from the repo root: python3 docs/notes/shelf-counts.py
"""
import collections
import glob
import json

groups = []
total = collections.Counter()
for f in sorted(glob.glob("data/groups/*.json")):
    d = json.load(open(f))
    g = collections.Counter()
    for c in d["categories"]:
        g["categories"] += 1
        for b in c["branches"]:
            g["branches"] += 1
            picks = b.get("picks") or []
            g["cards"] += len(picks)
            g["rejects"] += len(b.get("more") or [])
            g["answered" if picks else "open"] += 1
    groups.append((f.split("/")[-1].replace(".json", ""), g))
    total.update(g)

print("%-30s %5s %8s %8s %5s %6s %7s" % ("group", "cats", "branches", "answered", "open", "cards", "culled"))
for name, g in groups:
    print("%-30s %5d %8d %8d %5d %6d %7d" % (name, g["categories"], g["branches"], g["answered"], g["open"], g["cards"], g["rejects"]))
print("-" * 78)
print("%-30s %5d %8d %8d %5d %6d %7d" % ("TOTAL", total["categories"], total["branches"], total["answered"], total["open"], total["cards"], total["rejects"]))
print()
print("products examined (carded + culled with a reason): %d" % (total["cards"] + total["rejects"]))
print("branches answered: %d of %d, open: %d" % (total["answered"], total["branches"], total["open"]))
