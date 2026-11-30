# Follower concentration at comparable cutoffs

Validate the 12-row FameMetric report with a Frictionless Data Package. The descriptor links to the publisher's CSV and specifies dates, counts, categories, and a composite primary key. The CSV remains on FameMetric.

```sh
python -m pip install frictionless==5.21.0
frictionless validate https://andrewrober.github.io/which-feed-is-top-heavy/follower-cutoff-package/datapackage.json
```

The composite key is platform, cutoff type and selected row count. X and Facebook have two rows for 1,000 accounts because a fixed 1,000 and a rounded-up top 1% pick the same number in those archives. The cutoff type keeps those different comparisons distinct.

The share is summed follower counts for the selected rows divided by summed follower counts for the archive. One person can follow more than one account. The dates and archive sizes are part of the comparison. See the original report for how each archive was collected.

[Open the original report and methodology](https://famemetric.com/en/research/follower-concentration?via=fm-frictionless-data) · [Download the source CSV](https://famemetric.com/data/research/follower-concentration.csv)

Made by FameMetric with Codex assistance.
