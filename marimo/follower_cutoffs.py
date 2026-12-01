import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import csv
    import io
    import marimo as mo

    mo.md(
        """
        # How much of the archive sits at the top?

        An interactive example from **FameMetric**. Choose a cutoff and compare how
        much of each platform's recorded follower total comes from its leading
        accounts. Which platforms change the number of accounts included when
        you switch from 1,000 rows to 1%?
        """
    )
    return csv, io, mo


@app.cell
def _(csv, io):
    snapshot = """\
"platform","cutoff","leading_rows","archive_rows","leading_followers","archive_followers","from_utc","to_utc"
"x","fixed-rows","100","100000","4657349349","52399884021","2026-11-16","2026-11-20"
"x","fixed-rows","1000","100000","13689467941","52399884021","2026-11-16","2026-11-20"
"x","fixed-rows","10000","100000","32404205598","52399884021","2026-11-16","2026-11-20"
"x","top-1-percent","1000","100000","13689467941","52399884021","2026-11-16","2026-11-20"
"facebook","fixed-rows","100","100000","6891896891","202658044483","2026-11-16","2026-11-30"
"facebook","fixed-rows","1000","100000","25264065885","202658044483","2026-11-16","2026-11-30"
"facebook","fixed-rows","10000","100000","79415255978","202658044483","2026-11-16","2026-11-30"
"facebook","top-1-percent","1000","100000","25264065885","202658044483","2026-11-16","2026-11-30"
"instagram","fixed-rows","100","47921","13249500000","80777695772","2026-11-16","2026-11-28"
"instagram","fixed-rows","1000","47921","33210500000","80777695772","2026-11-16","2026-11-28"
"instagram","fixed-rows","10000","47921","64795500000","80777695772","2026-11-16","2026-11-28"
"instagram","top-1-percent","480","47921","25152500000","80777695772","2026-11-16","2026-11-28"
"""
    rows = list(csv.DictReader(io.StringIO(snapshot)))
    return (rows,)


@app.cell
def _(mo):
    cutoff = mo.ui.dropdown(
        options={
            "100 accounts": "100",
            "1,000 accounts": "1000",
            "10,000 accounts": "10000",
            "Top 1% of each archive": "top-1-percent",
        },
        value="1,000 accounts",
        label="Choose a cutoff",
    )
    cutoff
    return (cutoff,)


@app.cell
def _(cutoff, mo, rows):
    selected = [
        row
        for row in rows
        if (
            row["cutoff"] == "top-1-percent"
            if cutoff.value == "top-1-percent"
            else row["cutoff"] == "fixed-rows" and row["leading_rows"] == cutoff.value
        )
    ]
    platform_names = {"instagram": "Instagram", "x": "X", "facebook": "Facebook"}
    lines = [
        "| Platform | Leading accounts | Archive accounts | Share of recorded follows |",
        "|---|---:|---:|---:|",
    ]
    for row in sorted(selected, key=lambda item: -int(item["leading_followers"]) / int(item["archive_followers"])):
        share = int(row["leading_followers"]) / int(row["archive_followers"])
        lines.append(
            f"| {platform_names[row['platform']]} | {int(row['leading_rows']):,} "
            f"| {int(row['archive_rows']):,} | {share:.1%} |"
        )
    mo.md("\n".join(lines))
    return


@app.cell
def _(mo):
    mo.md(
        """
        **Try it.** The fixed cutoff uses the same number of accounts on each
        platform. The percentage cutoff gives each archive the same fraction
        of accounts and rounds the cutoff up to a whole row. Both divide the
        leading accounts' summed follower counts by the full archive's sum.

        Dates vary by platform from November 16 to November 30, 2026. Some
        counts are rounded. These shares describe the supplied archives.
        They do not estimate distinct people, engagement or audience overlap.

        [Source research and downloadable data](https://famemetric.com/en/research/follower-concentration?via=fm-marimo-cutoffs)
        · [Classroom CSV](../codap/follower-cutoffs.csv)

        The notebook was prepared with Codex assistance. The embedded CSV lets
        the controls recompute the result without requesting data from the source site.
        """
    )
    return


if __name__ == "__main__":
    app.run()
"platform","cutoff","leading_rows","archive_rows","leading_followers","archive_followers","from_utc","to_utc"
"x","fixed-rows","100","100000","4657349349","52399884021","2026-11-16","2026-11-20"
"x","fixed-rows","1000","100000","13689467941","52399884021","2026-11-16","2026-11-20"
"x","fixed-rows","10000","100000","32404205598","52399884021","2026-11-16","2026-11-20"
"x","top-1-percent","1000","100000","13689467941","52399884021","2026-11-16","2026-11-20"
"facebook","fixed-rows","100","100000","6891896891","202658044483","2026-11-16","2026-11-30"
"facebook","fixed-rows","1000","100000","25264065885","202658044483","2026-11-16","2026-11-30"
"facebook","fixed-rows","10000","100000","79415255978","202658044483","2026-11-16","2026-11-30"
"facebook","top-1-percent","1000","100000","25264065885","202658044483","2026-11-16","2026-11-30"
"instagram","fixed-rows","100","47921","13249500000","80777695772","2026-11-16","2026-11-28"
"instagram","fixed-rows","1000","47921","33210500000","80777695772","2026-11-16","2026-11-28"
"instagram","fixed-rows","10000","47921","64795500000","80777695772","2026-11-16","2026-11-28"
"instagram","top-1-percent","480","47921","25152500000","80777695772","2026-11-16","2026-11-28"
