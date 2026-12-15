#!/usr/bin/env python3
"""Draw docs/images/schematic.png from the design documents (needs matplotlib)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

fig, ax = plt.subplots(figsize=(14, 8), dpi=130)
ax.set_xlim(0, 28); ax.set_ylim(-1, 16); ax.set_aspect("equal"); ax.axis("off")
K = "#111"

def wire(*p): ax.plot([x for x, _ in p], [y for _, y in p], color=K, lw=1.4)
def dot(x, y): ax.plot(x, y, "o", color=K, ms=5)
def text(x, y, s, ha="left", size=9.5, **kw): ax.text(x, y, s, ha=ha, va="center", fontsize=size, **kw)
def box(x, y, w, h): ax.add_patch(Rectangle((x, y), w, h, fill=False, ec=K, lw=1.4))
def gnd(x, y):
    for i, w in enumerate((.45, .28, .12)): wire((x - w, y - i * .18), (x + w, y - i * .18))

def res_v(x, top, bot, label):
    m = (top + bot) / 2
    wire((x, top), (x, m + .7)); box(x - .25, m - .7, .5, 1.4); wire((x, m - .7), (x, bot))
    text(x + .45, m, label)

def res_h(x1, x2, y, label, dy=.65):
    m = (x1 + x2) / 2
    wire((x1, y), (m - .6, y)); box(m - .6, y - .22, 1.2, .44); wire((m + .6, y), (x2, y))
    text(m, y + dy, label, "center")

def cap_v(x, top, bot, label):
    m = (top + bot) / 2
    wire((x, top), (x, m + .15)); wire((x - .5, m + .15), (x + .5, m + .15))
    wire((x - .5, m - .15), (x + .5, m - .15)); wire((x, m - .15), (x, bot))
    text(x + .65, m, label)

def diode_up(x, top, bot, label, zener=False):
    """Vertical diode, anode at bottom."""
    m = (top + bot) / 2
    wire((x, bot), (x, m - .35))
    ax.add_patch(Polygon([(x - .35, m - .35), (x + .35, m - .35), (x, m + .25)], fill=False, ec=K, lw=1.4))
    wire((x - .35, m + .25), (x + .35, m + .25)); wire((x, m + .25), (x, top))
    if zener:
        wire((x - .35, m + .25), (x - .35, m + .05)); wire((x + .35, m + .25), (x + .35, m + .45))
    text(x + .55, m, label)

# Arduino and gate driver
box(.6, 6, 3.6, 4); text(2.4, 8, "Arduino Uno\nATmega328P", "center", 10)
box(7, 6, 3.6, 6); text(8.8, 11.3, "IR2110", "center", 11)
text(4.05, 9.4, "D9", "right"); wire((4.2, 9.4), (7, 9.4)); text(7.15, 9.4, "HIN")
for y, n in ((11.4, "VB"), (9.4, "HO"), (8.1, "VS"), (6.9, "VCC")): text(10.45, y, n, "right")
text(7.15, 7.9, "VDD"); wire((6.2, 7.9), (7, 7.9)); text(6.1, 7.9, "+5 V", "right")
text(8.8, 6.35, "LIN SD COM VSS", "center", 8.5); wire((8.8, 6), (8.8, 5.4)); gnd(8.8, 5.4)

# Input rail and MOSFET (drain top, source bottom)
text(10.9, 14.4, "+12 V", "right", 11); wire((11.1, 14.4), (18.2, 14.4))
cap_v(18.2, 14.4, 12.4, "C_in"); gnd(18.2, 12.4); dot(15.2, 14.4)
wire((15.2, 14.4), (15.2, 12.6)); box(14.3, 11, 1.8, 1.6); text(15.2, 11.8, "Q1", "center"); text(16.3, 11.8, "IRLZ44N")
wire((15.2, 11), (15.2, 8.1))

# Gate resistor
wire((10.6, 9.4), (12.4, 9.4)); box(12.4, 9.18, 1.2, .44); wire((13.6, 9.4), (13.9, 9.4), (13.9, 11.8), (14.3, 11.8))
text(13, 8.75, "Rg", "center")

# Bootstrap: Dboot from +12 V to VB, Cboot from VB to VS
wire((10.6, 11.4), (11.4, 11.4)); dot(11.4, 11.4)
wire((11.4, 11.4), (11.4, 11.7)); wire((11.05, 11.7), (11.75, 11.7))
ax.add_patch(Polygon([(11.05, 12.35), (11.75, 12.35), (11.4, 11.75)], fill=False, ec=K, lw=1.4))
wire((11.4, 12.35), (11.4, 13.2)); text(11.4, 13.55, "+12 V", "center"); text(11.9, 12.05, "Dboot")
wire((11.4, 11.4), (11.4, 10.4)); wire((10.9, 10.4), (11.9, 10.4)); wire((10.9, 10.0), (11.9, 10.0))
wire((11.4, 10.0), (11.4, 8.1)); text(12.05, 10.2, "Cboot 1 µF", size=8.5); dot(11.4, 8.1)
wire((10.6, 8.1), (16.6, 8.1)); dot(15.2, 8.1)
wire((10.6, 6.9), (11.3, 6.9)); text(11.45, 6.9, "+12 V")

# Output stage
diode_up(16.6, 8.1, 3, "D1\n1N5404"); dot(16.6, 8.1); gnd(16.6, 3)
wire((16.6, 8.1), (17.6, 8.1))
for i in range(4):
    ax.add_patch(matplotlib.patches.Arc((17.95 + .7 * i, 8.1), .7, .8, theta1=0, theta2=180, ec=K, lw=1.4))
text(19, 9.1, "L1  7.7 mH", "center"); wire((20.4, 8.1), (27, 8.1))
cap_v(21.4, 8.1, 3, "C1\n47 µF"); dot(21.4, 8.1); gnd(21.4, 3)
res_v(23.8, 8.1, 5.4, "R1 15k"); dot(23.8, 8.1); dot(23.8, 5.4); res_v(23.8, 5.4, 3, "R2 10k"); gnd(23.8, 3)
dot(27, 8.1); text(27, 8.7, "Vout", "center", 11); res_v(27, 8.1, 3, "Load"); gnd(27, 3)

# Feedback to A0: divider tap -> R3 -> A0, with Zener clamp to ground
res_h(23.8, 25.5, 5.4, "R3 1k", -.7); wire((25.5, 5.4), (25.5, 1.2), (.2, 1.2), (.2, 7), (.6, 7)); text(.75, 7, "A0")
dot(19, 1.2); diode_up(19, 1.2, .1, "Dz (Zener)"); gnd(19, .1)

fig.savefig(Path(__file__).resolve().parents[1] / "docs/images/schematic.png", bbox_inches="tight")
