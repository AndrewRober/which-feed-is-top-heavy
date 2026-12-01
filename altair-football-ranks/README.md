# Same seven players, two platform rankings

The sample CSV is a frozen copy of the [public FameMetric chart export](https://famemetric.com/data/research/football-instagram-x.csv), with source links and dates for all seven matched accounts. The app re-ranks the seven rows separately on each platform. The dropdown changes opacity while keeping both axes and sample fixed. The HTML table gives the same ranks without requiring JavaScript.

Install Altair 6.3.0 and run the build from this folder.

```sh
python -m pip install altair==6.3.0
python build.py
python -m http.server 8000
```

Open localhost:8000 to reproduce the chart. Rendering uses the pinned Vega browser libraries.
