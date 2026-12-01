# Which Feed Is Top-Heavy?

[Play the five-question browser quiz](https://andrewrober.github.io/which-feed-is-top-heavy/)

[Compare both cutoffs in Vega-Lite](https://andrewrober.github.io/which-feed-is-top-heavy/vega/) and download the chart specification to reuse the selection pattern.

[See how seven footballers rank across Instagram and X](https://andrewrober.github.io/which-feed-is-top-heavy/football-ranks/) in a RAWGraphs slope chart with a text table and source CSV.

[Compare Brazilian creator shortlists](https://andrewrober.github.io/which-feed-is-top-heavy/shortlist-overlap.html) with an Observable Plot and an accessible count table.

[Play Transfer Rooms](https://andrewrober.github.io/which-feed-is-top-heavy/transfer-rooms/), a short football puzzle built for Slow Cook's Three Rooms prompt. [Japanese edition](https://andrewrober.github.io/which-feed-is-top-heavy/transfer-rooms/ja.html).

A seven-minute warm-up for high-school statistics or news literacy. Students practice checking the numerator, the denominator, and what was actually counted before sharing a percentage. The quiz runs in one HTML file. It asks for no account and does not store students' answers. For offline use, save the `index.html` file and open it in a browser.

## Run the warm-up

1. **Predict, one minute.** Put this hypothetical claim on the board: “The top 1% of Instagram accounts reach 31.1% of Instagram users.” Ask what evidence would be needed before repeating it.
2. **Play, three minutes.** Have students answer the five questions in pairs. Pause after the last question and ask what the two numbers in the percentage calculation count.
3. **Check, two minutes.** Compare the two Instagram rows below. In this snapshot, adding 520 accounts to the numerator changes its share from 31.1% to 41.1%. The denominator stays the same.
4. **Rewrite, one minute.** Ask students to correct the opening claim and name one piece of missing evidence.

| Instagram snapshot | Leading accounts | Sum for these accounts | Sum for all 47,921 tracked accounts | Share |
| --- | ---: | ---: | ---: | ---: |
| Top 1%, rounded up to a whole account | 480 | 25,152,500,000 | 80,777,695,772 | 31.1% |
| Top 1,000 accounts | 1,000 | 33,210,500,000 | 80,777,695,772 | 41.1% |

## Answer key

A defensible rewrite is “In FameMetric's November snapshot, the leading 480 of the 47,921 tracked Instagram accounts accounted for about 31.1% of all follower counts summed across that sample.” The sample does not include every Instagram account. The same person can follow many of the sampled accounts, and some source counts are rounded. A measure of unique reach would need a defined audience, a time window, and evidence of which distinct users actually saw the content.

For a follow-up, ask students to compare `top-1-percent` across the three platform samples, then explain why 1% corresponds to 480 Instagram records and 1,000 records in each larger sample. The file includes the snapshot dates and the full numbers. The classroom figures above are fixed to the quiz snapshot retrieved November 30, 2026. The linked report can update.

[Source table, CSV, and methodology](https://famemetric.com/en/research/follower-concentration?via=fm-sift-worksheet)

Made by FameMetric with OpenAI Codex.

## Embed the quiz

The game is a single HTML file. It uses native buttons and moves focus to the new question after each reveal, so the same controls work with a keyboard or touch. To test the embed, give the frame an accessible title and start with only scripts enabled:

```html
<iframe title="Which Feed Is Top-Heavy?"
        src="https://andrewrober.github.io/which-feed-is-top-heavy/?publisher=gamedevjs"
        sandbox="allow-scripts"
        referrerpolicy="no-referrer"
        style="width: 100%; height: 720px; border: 0">
</iframe>
```

Resize the outer browser window to phone width and play all five questions. The frame document needs its own viewport settings. Use Tab and Enter to select an answer, then Tab to reach the next-question button. Reload to check that the score resets. The quiz works with no cookies, storage, external assets or access to the parent page.

Both optional source links are normal links. The minimal sandbox above keeps gameplay independent of those links. If your embed policy permits opening them in a new tab, add `allow-popups allow-popups-to-escape-sandbox` to the sandbox value. Otherwise, put a direct link to the quiz or source below your frame.

## What changes when the cutoff changes?

![Dot plot comparing both cutoffs. Instagram moves from 41.1% at 1,000 rows to 31.1% at 480 rows. X stays at 26.1%, and Facebook stays at 12.5%.](cutoff-change.png)

Both cutoffs use the same archived observations. Instagram has 47,921 rows, so switching from the largest 1,000 rows to the largest 1% drops 520 rows from the numerator. The other archives have 100,000 rows each, so those two cutoffs select the same 1,000 rows. The horizontal position shows a share of summed follower counts. It is a comparison of definitions within each archive, and the movement on the chart represents that choice. The percentages cannot tell us how many distinct people saw a post.

[Data and methods](https://famemetric.com/en/research/follower-concentration?via=fm-sift-worksheet)

## SQL lab for rank cutoffs

[How many rows are in a top 100?](https://andrewrober.github.io/which-feed-is-top-heavy/rank-lab/) uses DuckDB-Wasm to compare exact size, competition rank and the first N distinct follower counts. Change the cutoff and open **Read the SQL** to see the executed query. The input is a small, dated frequency table derived from [FameMetric's November Instagram and X comparison](https://famemetric.com/en/research/social-profile-coverage/ig-x?via=fm-duckdb-wasm#paired-rank-gaps). It contains one row per platform and distinct follower count. Each platform's frequencies add up to 3,036. No account names or handles are included.

## Open the cutoff lesson in CODAP

[Which cutoff is fair?](https://andrewrober.github.io/which-feed-is-top-heavy/codap/) is a 15-minute secondary statistics lesson on choosing a denominator, comparing percentage points, and writing an accurate headline. It includes a 12-row CSV, a CODAP import link, and an answer key.
