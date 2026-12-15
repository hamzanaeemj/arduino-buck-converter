#!/usr/bin/env python3
"""Regenerate docs/images/open_loop_comparison.png (needs matplotlib)."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((root / "data/open_loop.csv").open()))
duty = [float(r["duty"]) for r in rows]

plt.figure(figsize=(8, 4.5), dpi=150)
for key, label, style in [("ideal_v", "Ideal D·Vin", "--"),
                          ("simulated_v", "LTSpice", "o-"),
                          ("measured_v", "Hardware", "s-")]:
    plt.plot(duty, [float(r[key]) for r in rows], style, label=label)
plt.xlabel("Duty cycle")
plt.ylabel("Output voltage (V)")
plt.title("Open loop at 10 kHz: output falls short of D·Vin")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(root / "docs/images/open_loop_comparison.png")
