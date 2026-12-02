"""Generate the original FameMetric 2026 nominee media card."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK = "#f4f7ff"
MUTED = "#b0bad5"
BG = "#101526"
BLUE = "#a3d8ff"
ROSE = "#ffacce"
ROWS = [
    ("CDawgVA", "≈451K", "974,376"),
    ("Cellbit", "≈3M", "5,624,101"),
    ("IShowSpeed", "≈55M", "4,182,656"),
    ("lilsimsie", "—", "294,868"),
    ("ohnePixel", "—", "569,896"),
]

fig, ax = plt.subplots(figsize=(12, 6.75), dpi=120)
fig.patch.set_facecolor(BG)
ax.set_position([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

def label(x, y, text, **style):
    ax.text(x, y, text, va="center", color=style.pop("color", INK),
            fontsize=style.pop("size", 13), **style)

label(.055, .928, "FAMEMETRIC  /  THE GAME AWARDS 2026", color=BLUE, size=11, weight="bold")
label(.055, .836, "Five nominees, two follower archives", size=28, weight="bold")
label(.055, .769, "Cellbit leads the X readings. IShowSpeed leads the confirmed Instagram readings.",
      color=MUTED, size=14)
label(.070, .677, "CREATOR", size=11, color=MUTED, weight="bold")
label(.623, .677, "INSTAGRAM", size=11, color=ROSE, ha="right", weight="bold")
label(.925, .677, "X", size=11, color=BLUE, ha="right", weight="bold")

for index, (name, ig_value, x_value) in enumerate(ROWS):
    y = .607 - index * .091
    ax.add_patch(FancyBboxPatch((.055, y - .036), .89, .072, transform=ax.transAxes,
                               boxstyle="round,pad=0,rounding_size=.011",
                               linewidth=0, facecolor="#1c2740" if index % 2 == 0 else "#161f34"))
    label(.07, y, name, size=17, weight="bold")
    label(.623, y, ig_value, size=17, ha="right",
          color=ROSE if name == "IShowSpeed" else INK if ig_value != "—" else MUTED,
          weight="bold" if name == "IShowSpeed" else "normal")
    label(.925, y, x_value, size=17, ha="right", color=BLUE if name == "Cellbit" else INK,
          weight="bold" if name == "Cellbit" else "normal")

label(.055, .133, "Archived public follower counts • Nov 16–17, 2026 UTC",
      size=12, color=MUTED)
label(.055, .083, "≈ rounded reading    — no verified reading    •    Source: FameMetric.com",
      size=11, color=MUTED)
fig.savefig(Path(__file__).with_name("nominees.png"), facecolor=BG)
