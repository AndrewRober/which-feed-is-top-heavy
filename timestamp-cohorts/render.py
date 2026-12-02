"""Render a share card from FameMetric's public India profile comparison."""
from collections import Counter
import csv
from datetime import datetime, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SOURCE = "https://famemetric.com/data/research/india-audience-overlap.csv"
DRY_INK = "#101c30"
MUTED = "#425473"
IG = "#9b2557"
X = "#184c74"
PAPER = "#f7f5ef"


def get_counts():
    request = Request(SOURCE, headers={"User-Agent": "FameMetricHealthCheck/1.0"})
    with urlopen(request, timeout=20) as source:
        records = list(csv.DictReader(source.read().decode("utf-8-sig").splitlines()))
    cohorts = {"Same UTC date": Counter(), "Within 24 hours": Counter(), "All matched rows": Counter()}
    for row in records:
        ig_time = datetime.fromisoformat(row["instagram_observed_at_utc"])
        x_time = datetime.fromisoformat(row["x_observed_at_utc"])
        if ig_time.utcoffset() != timedelta(0) or x_time.utcoffset() != timedelta(0):
            raise ValueError("Expected source timestamps in UTC")
        ig_count = int(row["instagram_followers"])
        x_count = int(row["x_followers"])
        side = "IG" if ig_count > x_count else "X" if x_count > ig_count else "Tie"
        cohorts["All matched rows"][side] += 1
        if ig_time.date() == x_time.date():
            cohorts["Same UTC date"][side] += 1
        if abs(ig_time - x_time) <= timedelta(days=1):
            cohorts["Within 24 hours"][side] += 1
    return cohorts


def render(cohorts, output):
    figure, axis = plt.subplots(figsize=(12, 6.8), dpi=150, facecolor=PAPER)
    figure.subplots_adjust(left=0.275, right=0.935, top=0.66, bottom=0.21)
    axis.set_facecolor(PAPER)
    axis.set_xlim(0, 100)
    axis.set_ylim(-0.55, 2.7)
    axis.set_xticks([])
    axis.set_yticks([])
    for spine in axis.spines.values():
        spine.set_visible(False)

    figure.text(0.055, 0.917, "FAMEMETRIC  /  DATA NOTES", fontsize=10,
                color=MUTED, fontweight="bold")
    figure.text(0.055, 0.847, "Change the time rule, change the leader", fontsize=27,
                color=DRY_INK, fontweight="bold")
    figure.text(0.055, 0.795, "Share of matched creator profiles with a higher recorded follower count",
                fontsize=13, color=MUTED)
    axis.text(0, 2.62, "INSTAGRAM HIGHER", color=IG, fontsize=10, fontweight="bold", va="center")
    axis.text(100, 2.62, "X HIGHER", color=X, fontsize=10, fontweight="bold", va="center", ha="right")

    for y, (label, counts) in zip((2, 1, 0), cohorts.items()):
        total = sum(counts.values())
        left = 0
        for side, color in [("IG", IG), ("Tie", "#535b68"), ("X", X)]:
            count = counts[side]
            if count == 0:
                continue
            percent = 100 * count / total
            axis.barh(y, percent, left=left, height=0.49, color=color)
            if percent >= 16:
                axis.text(left + percent / 2, y, f"{percent:.1f}%  ·  {count}", color="white",
                          fontsize=13, weight="bold", va="center", ha="center")
            left += percent
        axis.text(-3, y + 0.064, label, ha="right", va="center",
                  fontsize=13, fontweight="bold", color=DRY_INK, clip_on=False)
        axis.text(-3, y - 0.145, f"{total} profiles", ha="right", va="center",
                  fontsize=10, color=MUTED, clip_on=False)
    figure.text(0.055, 0.143, "A 23:58 / 00:02 UTC pair is four minutes apart and spans two dates.",
                fontsize=12, fontweight="bold", color=DRY_INK)
    figure.text(0.055, 0.098, "Selected India cohort, November 2026 UTC. Some source counts are rounded.",
                fontsize=10.5, color=MUTED)
    figure.text(0.055, 0.063, "Data and methodology: famemetric.com/en/research/india-audience-overlap",
                fontsize=10.5, color=MUTED)
    figure.savefig(output, facecolor=PAPER)
    plt.close(figure)


if __name__ == "__main__":
    selected = get_counts()
    print(selected)
    render(selected, Path(__file__).with_name("timestamp-cohorts.png"))
