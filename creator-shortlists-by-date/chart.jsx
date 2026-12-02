import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

const rows = [
  { dates: 'Same date', instagramOnly: 12, both: 6, xOnly: 14 },
  { dates: 'Different dates', instagramOnly: 45, both: 40, xOnly: 40 },
];
const series = [
  { key: 'instagramOnly', label: 'Instagram only', color: '#80529e' },
  { key: 'both', label: 'Both', color: '#1d6375' },
  { key: 'xOnly', label: 'X only', color: '#52617d' },
];
const percent = new Intl.NumberFormat('en', { style: 'percent', maximumFractionDigits: 1 });

function Chart() {
  const [showShare, setShowShare] = useState(false);

  return (
    <>
      <div role="group" aria-label="Bar unit">
        <button type="button" aria-pressed={!showShare} onClick={() => setShowShare(false)}>Profile count</button>
        <button type="button" aria-pressed={showShare} onClick={() => setShowShare(true)}>Share of shortlist union</button>
      </div>
      <div aria-label="Series">
        {series.map(({ key, label, color }) => (
          <span key={key} style={{ margin: '0 .45rem', display: 'inline-block' }}>
            <span aria-hidden="true" style={{ color }}>■</span> {label}
          </span>
        ))}
      </div>
      <div id="plot">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={rows}
            layout="vertical"
            stackOffset={showShare ? 'expand' : 'none'}
            margin={{ top: 8, right: 14, bottom: 2, left: 0 }}
          >
            <CartesianGrid horizontal={false} stroke="#dadee8" />
            <XAxis
              type="number"
              domain={showShare ? [0, 1] : [0, 125]}
              ticks={showShare ? [0, .25, .5, .75, 1] : [0, 25, 50, 75, 100, 125]}
              tickFormatter={showShare ? value => percent.format(value) : undefined}
              tick={{ fontSize: 12 }}
            />
            <YAxis type="category" dataKey="dates" width={92} tick={{ fontSize: 12 }} />
            <Tooltip formatter={(count, name, item) => {
              const total = series.reduce((sum, { key }) => sum + item.payload[key], 0);
              return [showShare ? percent.format(count / total) : count, name];
            }} />
            {series.map(({ key, label, color }) => (
              <Bar key={key} dataKey={key} name={label} fill={color} stackId="membership" isAnimationActive={false} />
            ))}
          </BarChart>
        </ResponsiveContainer>
      </div>
    </>
  );
}

document.getElementById('chart').hidden = false;
createRoot(document.getElementById('app')).render(<Chart />);
