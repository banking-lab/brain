"""Compare matched advisory lookups including interpreter startup and freshness checks."""
from statistics import median
from subprocess import check_output
from time import perf_counter
import sys
from pathlib import Path

cmd = [sys.executable, "-B", str(Path(__file__).with_name("shift_left.py")), "assess",
       "ACC-01", "S051", "G002", "BKS-04"]
reference = check_output(cmd + ["--fresh"])
assert check_output(cmd) == reference
times = {"fresh": [], "warm": []}
for i in range(5):
    for mode in (["fresh", "warm"] if i % 2 else ["warm", "fresh"]):
        start = perf_counter()
        output = check_output(cmd + (["--fresh"] if mode == "fresh" else []))
        times[mode].append(perf_counter() - start)
        if output != reference:
            raise SystemExit("Results differ, invalid comparison")
for mode, values in times.items():
    print(mode, "median seconds", round(median(values), 4), "runs", len(values))
