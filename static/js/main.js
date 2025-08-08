async function fetchJson(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Request failed: ${res.status}`);
  return await res.json();
}

function setText(id, text) {
  const el = document.getElementById(id);
  if (el) el.textContent = text;
}

function renderSampleTable(sampleRows) {
  const table = document.getElementById('sample-table');
  if (!table) return;
  const thead = table.querySelector('thead');
  const tbody = table.querySelector('tbody');
  thead.innerHTML = '';
  tbody.innerHTML = '';
  if (!sampleRows || sampleRows.length === 0) return;

  const columns = Object.keys(sampleRows[0]);
  const headerRow = document.createElement('tr');
  for (const col of columns) {
    const th = document.createElement('th');
    th.textContent = col;
    headerRow.appendChild(th);
  }
  thead.appendChild(headerRow);

  for (const row of sampleRows) {
    const tr = document.createElement('tr');
    for (const col of columns) {
      const td = document.createElement('td');
      td.textContent = row[col];
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }
}

let chartInstance = null;
function renderChart(labels, values, label) {
  const ctx = document.getElementById('timeseries-canvas');
  if (!ctx) return;
  if (chartInstance) {
    chartInstance.destroy();
  }
  chartInstance = new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [{
        label: label || 'Series',
        data: values,
        fill: false,
        borderColor: 'rgb(75, 192, 192)',
        tension: 0.1,
        pointRadius: 2
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: { grid: { display: false } },
        y: { grid: { color: 'rgba(0,0,0,0.05)' }, beginAtZero: true }
      }
    }
  });
}

async function init() {
  try {
    const health = await fetchJson('/api/health');
    const healthEl = document.getElementById('health-indicator');
    if (healthEl) {
      healthEl.textContent = health.status === 'ok' ? 'healthy' : 'unhealthy';
      healthEl.className = `badge ${health.status === 'ok' ? 'bg-success' : 'bg-danger'}`;
    }
  } catch (e) {
    const healthEl = document.getElementById('health-indicator');
    if (healthEl) {
      healthEl.textContent = 'down';
      healthEl.className = 'badge bg-danger';
    }
  }

  try {
    const metrics = await fetchJson('/api/metrics');
    setText('records-count', metrics.recordCount ?? '—');
    setText('columns-count', metrics.columns ? metrics.columns.length : '—');
    setText('dataset-loaded', metrics.loaded ? 'Yes' : 'No');
    if (metrics.source) {
      const sourceEl = document.getElementById('data-source');
      if (sourceEl) sourceEl.textContent = `Source: ${metrics.source}`;
    }
    renderSampleTable(metrics.sampleRows || []);
  } catch (e) {
    console.error(e);
  }

  try {
    const ts = await fetchJson('/api/timeseries');
    const labelEl = document.getElementById('chart-label');
    if (labelEl) labelEl.textContent = ts.label || '';
    renderChart(ts.labels, ts.values, ts.label);
  } catch (e) {
    console.error(e);
  }
}

window.addEventListener('DOMContentLoaded', init);