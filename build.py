import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
fonts = json.load(open(os.path.join(HERE, 'fonts', 'fonts_b64.json')))

font_face_css = f"""
@font-face {{ font-family:'Plex Sans'; font-weight:400; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexSans-400']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:500; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexSans-500']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:600; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexSans-600']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:700; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexSans-700']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:400; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexMono-400']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:500; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexMono-500']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:700; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{fonts['PlexMono-700']}) format('woff2'); }}
"""

html = """<title>Mark's Retirement Buyout</title>
<style>
__FONTFACE__

:root{
  --ground:#F3F5F9;
  --surface:#FFFFFF;
  --surface-2:#EAF0FA;
  --line:#DBE3EF;
  --ink:#141821;
  --ink-muted:#5B6472;
  --ink-faint:#8B93A1;
  --gold:#E8540E;
  --gold-ink:#C2440A;
  --teal:#1D5FE0;
  --teal-ink:#1948B0;
  --green:#0F9D58;
  --green-bg:#E3F7EC;
  --red:#DC3B23;
  --shadow: 0 1px 2px rgba(20,24,33,0.06), 0 8px 24px rgba(20,24,33,0.07);
}

*{box-sizing:border-box;}
body{
  margin:0;
  background:var(--ground);
  color:var(--ink);
  font-family:'Plex Sans',system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;
}
.wrap{
  max-width:1180px;
  margin:0 auto;
  padding:40px 24px 80px;
  display:flex;
  flex-direction:column;
  gap:32px;
}

/* ---------- Header ---------- */
header{
  position:relative;
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:8px;
}
.masthead{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(30px,3.6vw,44px);
  line-height:1.1;
  margin:0;
  letter-spacing:-0.01em;
  text-wrap:balance;
  text-align:center;
  cursor:pointer;
  transition:opacity .15s;
}
.masthead:hover{ opacity:0.8; }
.masthead:focus-visible{ outline:2px solid var(--gold); outline-offset:6px; border-radius:4px; }
.masthead .accent{
  color:var(--gold-ink);
}

/* ---------- Progressive reveal ---------- */
.reveal{ display:block; }
.wrap.collapsed .reveal{ display:none; }
.right-col{ display:flex; flex-direction:column; gap:20px; }
.wrap.collapsed .grid{ grid-template-columns:1fr; justify-items:center; }
.wrap.collapsed .panel{ width:100%; max-width:420px; }

/* ---------- Headline verdict ---------- */
.verdict{
  background:linear-gradient(135deg, var(--surface-2), var(--surface));
  border:1px solid var(--line);
  border-radius:20px;
  padding:32px clamp(20px,4vw,48px);
  box-shadow:var(--shadow);
  text-align:center;
}
.verdict-line{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(34px,6vw,64px);
  line-height:1.08;
  margin:0;
  text-wrap:balance;
}
.verdict-line .sell{ color:var(--teal-ink); }
.verdict-line .stay{ color:var(--green); }

/* ---------- Layout: controls + cards ---------- */
.grid{
  display:grid;
  grid-template-columns:340px 1fr;
  gap:24px;
  align-items:start;
}
@media (max-width:860px){
  .grid{ grid-template-columns:1fr; }
}

/* ---------- Control panel ---------- */
.panel{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px;
  box-shadow:var(--shadow);
  display:flex;
  flex-direction:column;
  gap:20px;
  position:sticky;
  top:20px;
}
.panel h2{
  font-family:'Plex Mono',monospace;
  font-size:13px;
  letter-spacing:0.12em;
  text-transform:uppercase;
  color:var(--ink-faint);
  margin:0;
  padding-bottom:14px;
  border-bottom:1px solid var(--line);
}
.control{ display:flex; flex-direction:column; gap:8px; }
.control-label{
  font-size:16px;
  font-weight:500;
  color:var(--ink);
}
.control-hint{
  font-size:13px;
  color:var(--ink-faint);
}
.input-wrap{
  display:flex;
  align-items:center;
  gap:6px;
  background:var(--surface-2);
  border:1px solid var(--line);
  border-radius:10px;
  padding:0 12px;
  transition:border-color .12s, box-shadow .12s;
}
.input-wrap:focus-within{
  border-color:var(--gold);
  box-shadow:0 0 0 3px color-mix(in srgb, var(--gold) 22%, transparent);
}
.input-affix{
  font-family:'Plex Mono',monospace;
  font-weight:600;
  font-size:19px;
  color:var(--ink-faint);
  white-space:nowrap;
}
.input-affix.suffix{ order:2; }
.input-wrap input[type=text]{
  order:1;
  flex:1;
  min-width:0;
  border:none;
  background:transparent;
  outline:none;
  font-family:'Plex Mono',monospace;
  font-weight:700;
  font-size:20px;
  color:var(--gold-ink);
  padding:10px 0;
  font-variant-numeric:tabular-nums;
}
.input-wrap input[type=text]::selection{ background:var(--gold); color:#1E1A12; }
.reset-link{
  align-self:flex-start;
  font-family:'Plex Mono',monospace;
  font-size:13px;
  color:var(--ink-faint);
  background:none;
  border:none;
  text-decoration:underline;
  cursor:pointer;
  padding:0;
}
.reset-link:hover{ color:var(--ink); }

/* ---------- Comparison cards ---------- */
.cards{
  display:grid;
  grid-template-columns:1fr 1fr;
  gap:16px;
}
@media (max-width:640px){ .cards{ grid-template-columns:1fr; } }
.card{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px 24px;
  box-shadow:var(--shadow);
}
.card-head{
  display:flex;
  align-items:center;
  gap:8px;
  margin-bottom:14px;
}
.dot{ width:9px; height:9px; border-radius:50%; }
.dot.teal{ background:var(--teal); }
.dot.green{ background:var(--green); }
.card-title{
  font-family:'Plex Mono',monospace;
  font-size:13px;
  letter-spacing:0.1em;
  text-transform:uppercase;
  color:var(--ink-muted);
}
.card-total{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(32px,3.6vw,44px);
  margin:0 0 16px;
  font-variant-numeric:tabular-nums;
}
.card.sell .card-total{ color:var(--teal-ink); }
.card.stay .card-total{ color:var(--green); }
.line-item{
  display:flex;
  justify-content:space-between;
  padding:8px 0;
  border-top:1px solid var(--line);
  font-size:16px;
}
.line-item:first-of-type{ border-top:none; }
.line-item .k{ color:var(--ink-muted); }
.line-item .v{
  font-family:'Plex Mono',monospace;
  font-weight:500;
  font-variant-numeric:tabular-nums;
}
.line-item.total{ border-top:1px solid var(--ink-faint); margin-top:4px; padding-top:12px; }
.line-item.total .k{ color:var(--ink); font-weight:600; }
.line-item.total .v{ font-weight:700; font-size:18px; }

/* ---------- Chart ---------- */
.chart-card{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px 24px 12px;
  box-shadow:var(--shadow);
}
.chart-head{
  display:flex;
  justify-content:space-between;
  align-items:baseline;
  flex-wrap:wrap;
  gap:8px;
  margin-bottom:6px;
}
.chart-title{
  font-family:'Plex Mono',monospace;
  font-size:13px;
  letter-spacing:0.1em;
  text-transform:uppercase;
  color:var(--ink-muted);
}
.legend{ display:flex; gap:16px; }
.legend-item{
  display:flex; align-items:center; gap:6px;
  font-size:14px; color:var(--ink-muted);
  font-family:'Plex Mono',monospace;
}
.legend-swatch{ width:10px; height:10px; border-radius:2px; }
#chart{ width:100%; height:auto; display:block; overflow:visible; }
.bar-mark{ transition:opacity .12s; }
.bar-mark:hover{ opacity:0.75; cursor:pointer; }
#tooltip{
  position:absolute;
  pointer-events:none;
  background:var(--ink);
  color:var(--ground);
  font-family:'Plex Mono',monospace;
  font-size:14px;
  padding:9px 12px;
  border-radius:8px;
  line-height:1.5;
  box-shadow:0 8px 20px rgba(0,0,0,0.25);
  opacity:0;
  transform:translate(-50%,-100%);
  transition:opacity .1s;
  white-space:nowrap;
  z-index:10;
}
#tooltip b{ color:var(--green); }
#tooltip .row{ display:flex; justify-content:space-between; gap:14px; }

/* ---------- Table ---------- */
.table-card{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px 24px;
  box-shadow:var(--shadow);
}
.table-scroll{ overflow-x:auto; }
table{
  width:100%;
  border-collapse:collapse;
  font-family:'Plex Mono',monospace;
  font-size:12.5px;
  min-width:680px;
}
thead th{
  text-align:right;
  font-weight:500;
  color:var(--ink-faint);
  text-transform:uppercase;
  font-size:10.5px;
  letter-spacing:0.06em;
  padding:0 10px 10px;
  border-bottom:1px solid var(--line);
  white-space:nowrap;
}
thead th:first-child{ text-align:left; }
tbody td{
  text-align:right;
  padding:9px 10px;
  border-bottom:1px solid var(--line);
  font-variant-numeric:tabular-nums;
  white-space:nowrap;
}
tbody td:first-child{ text-align:left; font-family:'Plex Sans',sans-serif; font-weight:500; color:var(--ink); }
tbody tr:last-child td{ border-bottom:none; }
tbody tr:hover td{ background:var(--surface-2); }
td.cum{ color:var(--green); font-weight:600; }
td.gap.positive{ color:var(--green); }
tfoot td{
  padding:12px 10px;
  border-top:2px solid var(--ink-faint);
  font-weight:700;
  color:var(--ink);
}
tfoot td:first-child{ font-family:'Plex Sans',sans-serif; }

footer{
  text-align:center;
  font-family:'Plex Mono',monospace;
  font-size:13px;
  color:var(--ink-faint);
  padding-top:8px;
}
</style>

<div class="wrap collapsed" id="app">

  <header>
    <h1 class="masthead" id="revealTrigger" role="button" tabindex="0" aria-expanded="false">Mark's Retirement <span class="accent">Buyout</span></h1>
  </header>

  <div class="verdict reveal">
    <p class="verdict-line"><span class="stay" id="vStay">$4.2M</span> <span id="vYearsLabel">over 5 years</span> &nbsp;vs.&nbsp; <span class="sell" id="vSell">$2.6M</span> today</p>
  </div>

  <div class="grid">

    <div class="panel">
      <h2>Deal Inputs</h2>

      <div class="control">
        <label class="control-label" for="gdc">Starting GDC</label>
        <div class="input-wrap">
          <span class="input-affix">$</span>
          <input type="text" inputmode="decimal" id="gdc" value="850,000">
        </div>
        <span class="control-hint">Current annual revenue on the book</span>
      </div>

      <div class="control">
        <label class="control-label" for="mult">Sale multiple</label>
        <div class="input-wrap">
          <input type="text" inputmode="decimal" id="mult" value="3.0">
          <span class="input-affix suffix">&times;</span>
        </div>
        <span class="control-hint">What a buyer pays, as a multiple of GDC</span>
      </div>

      <div class="control">
        <label class="control-label" for="years">Runway to retirement</label>
        <div class="input-wrap">
          <input type="text" inputmode="numeric" id="years" value="5">
          <span class="input-affix suffix">yrs</span>
        </div>
        <span class="control-hint">Length of the 50/50 partnership</span>
      </div>

      <div class="control">
        <label class="control-label" for="growth">Market growth on the book</label>
        <div class="input-wrap">
          <input type="text" inputmode="decimal" id="growth" value="5.0">
          <span class="input-affix suffix">%</span>
        </div>
        <span class="control-hint">Annual AUM appreciation, existing book</span>
      </div>

      <div class="control">
        <label class="control-label" for="newbiz">New business closed / yr</label>
        <div class="input-wrap">
          <span class="input-affix">$</span>
          <input type="text" inputmode="decimal" id="newbiz" value="2,000,000">
        </div>
        <span class="control-hint">New assets brought in &times; 1% fee, added to the book</span>
      </div>

      <button class="reset-link" id="resetBtn">Reset to base case</button>
    </div>

    <div class="right-col reveal">

      <div class="cards">
        <div class="card stay">
          <div class="card-head"><span class="dot green"></span><span class="card-title" id="stayTitle">50/50 Partnership, Year 5</span></div>
          <p class="card-total" id="stayTotal">$4,246,547</p>
          <div class="line-item"><span class="k" id="stayIncomeLabel">Income, years 1&ndash;5</span><span class="v" id="stayIncome">$2,453,520</span></div>
          <div class="line-item"><span class="k">Final buyout</span><span class="v" id="stayBuyout">$1,793,028</span></div>
          <div class="line-item total"><span class="k">Total to Mark</span><span class="v" id="stayTotal2">$4,246,547</span></div>
        </div>
        <div class="card sell">
          <div class="card-head"><span class="dot teal"></span><span class="card-title">Sell Today</span></div>
          <p class="card-total" id="sellTotal">$2,550,000</p>
          <div class="line-item"><span class="k">Starting GDC</span><span class="v" id="sellGdc">$850,000</span></div>
          <div class="line-item"><span class="k">Sale multiple</span><span class="v" id="sellMultLine">3.0&times;</span></div>
          <div class="line-item total"><span class="k">Cash at close</span><span class="v" id="sellTotal2">$2,550,000</span></div>
        </div>
      </div>

      <div class="chart-card">
        <div class="chart-head">
          <span class="chart-title">Cumulative Payout, Year by Year</span>
          <div class="legend">
            <div class="legend-item"><span class="legend-swatch" style="background:var(--green);"></span>Income</div>
            <div class="legend-item"><span class="legend-swatch" style="background:var(--teal);"></span>Buyout</div>
            <div class="legend-item"><span class="legend-swatch" style="background:var(--teal); opacity:0.55;"></span>Sell today</div>
          </div>
        </div>
        <svg id="chart" viewBox="0 0 900 320" preserveAspectRatio="xMidYMid meet"></svg>
      </div>

      <div class="table-card">
        <div class="chart-title" style="margin-bottom:14px;">Year-by-Year Detail</div>
        <div class="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Year</th>
                <th>GDC</th>
                <th>Mark's income</th>
                <th>Cumulative income</th>
                <th>Buyout this year</th>
                <th>Gap vs. selling today</th>
              </tr>
            </thead>
            <tbody id="tbody"></tbody>
            <tfoot>
              <tr>
                <td>Buyout, year <span id="footYear">5</span></td>
                <td></td>
                <td></td>
                <td></td>
                <td id="footBuyout">$1,793,028</td>
                <td></td>
              </tr>
            </tfoot>
          </table>
        </div>
      </div>

    </div>
  </div>

  <footer class="reveal">Illustrative model &middot; 1% fee assumption on new assets closed &middot; not a guarantee of future performance</footer>
</div>

<div id="tooltip"></div>

<script>
const FEE_RATE = 0.01;

const els = {
  gdc: document.getElementById('gdc'),
  mult: document.getElementById('mult'),
  years: document.getElementById('years'),
  growth: document.getElementById('growth'),
  newbiz: document.getElementById('newbiz'),
};
const split = 0.5;

const fmtMoney = (n, digits) => {
  digits = digits === undefined ? 0 : digits;
  const sign = n < 0 ? '-' : '';
  n = Math.abs(n);
  return sign + '$' + n.toLocaleString('en-US', {maximumFractionDigits: digits, minimumFractionDigits: digits});
};
const fmtCompact = (n) => {
  const sign = n < 0 ? '-' : '+';
  const abs = Math.abs(n);
  if (abs >= 1000000) return sign + '$' + (abs/1000000).toLocaleString('en-US',{maximumFractionDigits:2}) + 'M';
  return sign + '$' + (abs/1000).toLocaleString('en-US',{maximumFractionDigits:0}) + 'K';
};
const fmtM = (n) => '$' + (n/1000000).toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1}) + 'M';

const cleanNumber = (str) => {
  if(str == null) return 0;
  const cleaned = String(str).replace(/[^0-9.-]/g, '');
  const n = parseFloat(cleaned);
  return isNaN(n) ? 0 : n;
};

function compute(){
  const gdc0 = Math.max(0, cleanNumber(els.gdc.value));
  const mult = Math.max(0, cleanNumber(els.mult.value));
  const years = Math.max(1, Math.round(cleanNumber(els.years.value)) || 1);
  const growth = cleanNumber(els.growth.value) / 100;
  const newbiz = Math.max(0, cleanNumber(els.newbiz.value));

  const rows = [];
  let book = gdc0;
  let cumIncome = 0;
  for(let t=1; t<=years; t++){
    const income = split * book;
    cumIncome += income;
    const bookAfterGrowth = book * (1+growth) + FEE_RATE * newbiz;
    rows.push({
      year: t,
      bookBOY: book,
      income: income,
      cumIncome: cumIncome,
      soldThisYear: cumIncome + mult * split * bookAfterGrowth,
    });
    book = bookAfterGrowth;
  }
  const finalBuyout = mult * split * book;
  const totalToMark = cumIncome + finalBuyout;
  const sellToday = mult * gdc0;

  return { gdc0, mult, years, growth, newbiz, rows, finalBookBOY: book, finalBuyout, cumIncome, totalToMark, sellToday };
}

function render(){
  const r = compute();

  // ---- verdict ----
  document.getElementById('vSell').textContent = fmtM(r.sellToday);
  document.getElementById('vStay').textContent = fmtM(r.totalToMark);
  document.getElementById('vYearsLabel').textContent = 'over ' + r.years + (r.years===1?' year':' years');

  // ---- cards ----
  document.getElementById('sellTotal').textContent = fmtMoney(r.sellToday);
  document.getElementById('sellTotal2').textContent = fmtMoney(r.sellToday);
  document.getElementById('sellGdc').textContent = fmtMoney(r.gdc0);
  document.getElementById('sellMultLine').textContent = r.mult.toFixed(1) + '×';

  document.getElementById('stayTitle').textContent = '50/50 Partnership, Year ' + r.years;
  document.getElementById('stayIncomeLabel').textContent = 'Income, years 1–' + r.years;
  document.getElementById('stayIncome').textContent = fmtMoney(r.cumIncome);
  document.getElementById('stayBuyout').textContent = fmtMoney(r.finalBuyout);
  document.getElementById('stayTotal').textContent = fmtMoney(r.totalToMark);
  document.getElementById('stayTotal2').textContent = fmtMoney(r.totalToMark);
  document.getElementById('footYear').textContent = r.years;
  document.getElementById('footBuyout').textContent = fmtMoney(r.finalBuyout);

  // ---- table ----
  const tbody = document.getElementById('tbody');
  tbody.innerHTML = '';
  r.rows.forEach(row => {
    const gap = row.soldThisYear - r.sellToday;
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>Year ${row.year}</td>
      <td>${fmtMoney(row.bookBOY)}</td>
      <td>${fmtMoney(row.income)}</td>
      <td class="cum">${fmtMoney(row.cumIncome)}</td>
      <td>${fmtMoney(row.soldThisYear)}</td>
      <td class="gap ${gap>=0?'positive':''}">${fmtCompact(gap)}</td>
    `;
    tbody.appendChild(tr);
  });

  renderChart(r);
}

function renderChart(r){
  const svg = document.getElementById('chart');
  const W = 900, H = 320;
  const padL = 56, padR = 16, padT = 16, padB = 34;
  const plotW = W - padL - padR, plotH = H - padT - padB;

  const n = r.years;
  const maxVal = Math.max(r.totalToMark, r.sellToday) * 1.08;
  const bw = plotW / n * 0.6;
  const gap = plotW / n;

  const yScale = v => padT + plotH - (v/maxVal)*plotH;
  const xScale = i => padL + gap*i + (gap-bw)/2;

  let svgParts = [];

  // gridlines
  const gridN = 4;
  for(let g=0; g<=gridN; g++){
    const val = maxVal/gridN*g;
    const y = yScale(val);
    svgParts.push(`<line x1="${padL}" x2="${W-padR}" y1="${y}" y2="${y}" stroke="var(--line)" stroke-width="1"/>`);
    svgParts.push(`<text x="${padL-8}" y="${y+4}" text-anchor="end" font-family="Plex Mono, monospace" font-size="12" fill="var(--ink-faint)">${fmtM(val)}</text>`);
  }

  // sell-today reference line
  const sellY = yScale(r.sellToday);
  svgParts.push(`<line x1="${padL}" x2="${W-padR}" y1="${sellY}" y2="${sellY}" stroke="var(--teal)" stroke-width="2" stroke-dasharray="5,4" opacity="0.7"/>`);

  // bars: income segment (orange) + buyout segment for final year (dark ink, high contrast)
  r.rows.forEach((row, i) => {
    const x = xScale(i);
    const isLast = i === r.rows.length - 1;
    const incomeTop = yScale(row.cumIncome);
    const baseY = yScale(0);
    svgParts.push(`<rect class="bar-mark" data-i="${i}" x="${x}" y="${incomeTop}" width="${bw}" height="${baseY-incomeTop}" rx="3" fill="var(--green)"/>`);
    if(isLast){
      const totalTop = yScale(r.totalToMark);
      svgParts.push(`<rect class="bar-mark" data-i="${i}" data-buyout="1" x="${x}" y="${totalTop}" width="${bw}" height="${incomeTop-totalTop}" rx="3" fill="var(--teal)"/>`);
      svgParts.push(`<line x1="${x}" x2="${x+bw}" y1="${incomeTop}" y2="${incomeTop}" stroke="var(--surface)" stroke-width="2"/>`);
    }
    svgParts.push(`<text x="${x+bw/2}" y="${H-padB+16}" text-anchor="middle" font-family="Plex Mono, monospace" font-size="12.5" fill="var(--ink-faint)">${row.year}</text>`);
  });

  svg.innerHTML = svgParts.join('');

  // hover
  const tooltip = document.getElementById('tooltip');
  const marks = svg.querySelectorAll('.bar-mark');
  marks.forEach(m => {
    m.addEventListener('mousemove', (e) => {
      const i = +m.getAttribute('data-i');
      const row = r.rows[i];
      const rect = svg.getBoundingClientRect();
      const scaleX = rect.width / W;
      const scaleY = rect.height / H;
      const px = rect.left + (+m.getAttribute('x') + bw/2) * scaleX;
      const py = rect.top + (+m.getAttribute('y')) * scaleY;
      let html = `<div class="row"><span>Year ${row.year}</span></div>`;
      html += `<div class="row"><span>Cumulative income</span><b>${fmtMoney(row.cumIncome)}</b></div>`;
      if(i === r.rows.length-1){
        html += `<div class="row"><span>+ buyout</span><b style="color:var(--teal)">${fmtMoney(r.finalBuyout)}</b></div>`;
        html += `<div class="row"><span>Total to Mark</span><b>${fmtMoney(r.totalToMark)}</b></div>`;
      }
      tooltip.innerHTML = html;
      tooltip.style.left = px + 'px';
      tooltip.style.top = (py - 8) + 'px';
      tooltip.style.opacity = 1;
    });
    m.addEventListener('mouseleave', () => { tooltip.style.opacity = 0; });
  });
}

const fieldFormatters = {
  gdc: v => Math.max(0, Math.round(v)).toLocaleString('en-US'),
  mult: v => Math.max(0, v).toFixed(1),
  years: v => String(Math.max(1, Math.round(v) || 1)),
  growth: v => v.toFixed(1),
  newbiz: v => Math.max(0, Math.round(v)).toLocaleString('en-US'),
};

Object.entries(els).forEach(([key, el]) => {
  el.addEventListener('input', render);
  el.addEventListener('blur', () => {
    el.value = fieldFormatters[key](cleanNumber(el.value));
    render();
  });
  el.addEventListener('keydown', (e) => { if(e.key === 'Enter') el.blur(); });
});

document.getElementById('resetBtn').addEventListener('click', () => {
  els.gdc.value = '850,000';
  els.mult.value = '3.0';
  els.years.value = '5';
  els.growth.value = '5.0';
  els.newbiz.value = '2,000,000';
  render();
});

const app = document.getElementById('app');
const revealTrigger = document.getElementById('revealTrigger');
function toggleReveal(){
  const nowCollapsed = app.classList.toggle('collapsed');
  revealTrigger.setAttribute('aria-expanded', String(!nowCollapsed));
}
revealTrigger.addEventListener('click', toggleReveal);
revealTrigger.addEventListener('keydown', (e) => {
  if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); toggleReveal(); }
});

render();
</script>
"""

html = html.replace('__FONTFACE__', font_face_css)

out_path = os.path.join(HERE, 'index.html')
open(out_path, 'w').write(html)
print('wrote', out_path, len(html), 'chars')
