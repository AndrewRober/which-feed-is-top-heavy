from csv import DictReader
from pathlib import Path

import altair as alt

folder = Path(__file__).resolve().parent
with (folder / "observations.csv").open(newline="", encoding="utf-8-sig") as file:
    rows = list(DictReader(file))

players = [row["display_name"] for row in rows]
assert len(players) == len(set(players)) == 7
values = []
for platform, field in [("Instagram", "instagram"), ("X", "x")]:
    ordered = sorted(rows, key=lambda row: int(row[field + "_followers"]), reverse=True)
    assert len({row[field + "_followers"] for row in ordered}) == len(ordered)
    for rank, row in enumerate(ordered, start=1):
        values.append(
            {"platform": platform, "player": row["display_name"], "rank": rank,
             "followers": int(row[field + "_followers"]),
             "date": row[field + "_observed_at_utc"][:10]}
        )

choice = alt.param(
    name="playerChoice", value="All players",
    bind=alt.binding_select(options=["All players", *players], name="Highlight "),
)
is_selected = (choice == "All players") | (alt.datum.player == choice)
color = alt.Color(
    "player:N", legend=None, scale=alt.Scale(domain=players, scheme="dark2"),
)
base = alt.Chart(alt.Data(values=values)).encode(
    x=alt.X("platform:N", sort=["Instagram", "X"], title=None,
            scale=alt.Scale(padding=0.28), axis=alt.Axis(labelAngle=0, labelFontSize=13)),
    y=alt.Y("rank:Q", title="Rank among these seven",
            scale=alt.Scale(domain=[7.5, 0.5], nice=False),
            axis=alt.Axis(values=list(range(1, 8)))),
    opacity=alt.when(is_selected).then(alt.value(1)).otherwise(alt.value(0.14)),
    color=color,
)
lines = base.mark_line(strokeWidth=2).encode(detail="player:N", order="platform:N")
dots = base.mark_circle(size=100).encode(
    tooltip=[alt.Tooltip("player:N", title="Player"), "platform:N", "rank:Q",
             alt.Tooltip("followers:Q", format=",d"), "date:N"]
)
chart = (lines + dots).add_params(choice).properties(width="container", height=280)
chart.save(folder / "ranks.vl.json")
