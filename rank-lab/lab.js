const cutoff = document.getElementById('cutoff');
const status = document.getElementById('status');
const query = document.getElementById('query');
const output = document.getElementById('results');
const tie = document.getElementById('tie');

function statement(n) {
  return `WITH ranks AS (
  SELECT platform, accounts,
         1 + coalesce(sum(accounts) OVER (
           PARTITION BY platform ORDER BY followers DESC
           ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING
         ), 0) AS competition_rank,
         row_number() OVER (
           PARTITION BY platform ORDER BY followers DESC
         ) AS distinct_count_rank
  FROM follower_buckets
)
SELECT platform,
       least(${n}, sum(accounts)) AS exact_rows,
       sum(accounts) FILTER (WHERE competition_rank <= ${n}) AS competition_rows,
       sum(accounts) FILTER (WHERE distinct_count_rank <= ${n}) AS distinct_rows
FROM ranks
GROUP BY platform
ORDER BY platform`;
}

async function init() {
  const duckdb = await import('https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.32.0/+esm');
  const bundle = await duckdb.selectBundle(duckdb.getJsDelivrBundles());
  const workerUrl = URL.createObjectURL(new Blob([`importScripts(${JSON.stringify(bundle.mainWorker)});`], {
    type: 'text/javascript',
  }));
  const instance = new duckdb.AsyncDuckDB(new duckdb.VoidLogger(), new Worker(workerUrl));
  try {
    await instance.instantiate(bundle.mainModule, bundle.pthreadWorker);
  } finally {
    URL.revokeObjectURL(workerUrl);
  }

  const source = await fetch('follower-buckets.csv');
  if (!source.ok) throw new Error('Could not load the follower-count table');
  await instance.registerFileText('follower-buckets.csv', await source.text());
  const connection = await instance.connect();
  await connection.query(`CREATE TABLE follower_buckets AS
    SELECT * FROM read_csv('follower-buckets.csv', header = true,
      columns = {'platform': 'VARCHAR', 'followers': 'BIGINT', 'accounts': 'INTEGER'})`);

  async function run() {
    cutoff.disabled = true;
    const sql = statement(Number(cutoff.value));
    query.textContent = sql;
    try {
      const rows = (await connection.query(sql)).toArray();
      output.replaceChildren(...rows.map(row => {
        const tr = document.createElement('tr');
        const name = document.createElement('th');
        name.scope = 'row';
        name.textContent = row.platform;
        tr.append(name);
        for (const value of [row.exact_rows, row.competition_rows, row.distinct_rows]) {
          const td = document.createElement('td');
          td.textContent = Number(value).toLocaleString('en');
          tr.append(td);
        }
        return tr;
      }));
      status.textContent = `Results for cutoff ${cutoff.value}.`;
      tie.textContent = cutoff.value === '99' || cutoff.value === '100'
        ? 'Five published Instagram counts of 38 million share rank 99. A competition-rank cutoff keeps the whole tie.'
        : '';
    } catch (error) {
      output.replaceChildren();
      status.textContent = 'The query failed. Try changing the cutoff or open the source data.';
      console.error(error);
    } finally {
      cutoff.disabled = false;
    }
  }

  cutoff.addEventListener('change', run);
  await run();
}

init().catch(error => {
  status.textContent = 'DuckDB could not load. The original comparison and CSV are available below.';
  console.error(error);
});
