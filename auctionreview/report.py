"""Self-contained interactive HTML report (no external assets, light+dark)."""

from __future__ import annotations

import json
from datetime import date

TEMPLATE = r"""<title>__TITLE__</title>
<style>
  :root {
    --surface-1:#fcfcfb; --page:#f9f9f7; --ink:#0b0b0b; --ink-2:#52514e;
    --muted:#898781; --grid:#e1e0d9; --border:rgba(11,11,11,0.10);
    --accent:#2a78d6; --accent-deep:#1c5cab; --seq-250:#86b6ef;
    --good:#0ca30c; --warning:#fab219; --serious:#ec835a; --critical:#d03b3b;
    --good-text:#006300;
  }
  @media (prefers-color-scheme: dark) { :root {
    --surface-1:#1a1a19; --page:#0d0d0d; --ink:#ffffff; --ink-2:#c3c2b7;
    --muted:#898781; --grid:#2c2c2a; --border:rgba(255,255,255,0.10);
    --accent:#3987e5; --accent-deep:#86b6ef; --seq-250:#184f95;
    --good-text:#0ca30c;
  } }
  :root[data-theme="dark"] {
    --surface-1:#1a1a19; --page:#0d0d0d; --ink:#ffffff; --ink-2:#c3c2b7;
    --muted:#898781; --grid:#2c2c2a; --border:rgba(255,255,255,0.10);
    --accent:#3987e5; --accent-deep:#86b6ef; --seq-250:#184f95;
    --good-text:#0ca30c;
  }
  :root[data-theme="light"] {
    --surface-1:#fcfcfb; --page:#f9f9f7; --ink:#0b0b0b; --ink-2:#52514e;
    --muted:#898781; --grid:#e1e0d9; --border:rgba(11,11,11,0.10);
    --accent:#2a78d6; --accent-deep:#1c5cab; --seq-250:#86b6ef;
    --good-text:#006300;
  }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--page); color:var(--ink);
         font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif; }
  .wrap { max-width:1200px; margin:0 auto; padding:24px 16px 64px; }
  h1 { font-size:22px; margin:0 0 4px; }
  .sub { color:var(--ink-2); margin:0 0 20px; }
  .tiles { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr));
           gap:12px; margin-bottom:20px; }
  .tile { background:var(--surface-1); border:1px solid var(--border);
          border-radius:10px; padding:14px 16px; }
  .tile .v { font-size:26px; font-weight:650; }
  .tile .l { color:var(--ink-2); font-size:12px; margin-top:2px; }
  .filters { display:flex; flex-wrap:wrap; gap:10px; align-items:center;
             background:var(--surface-1); border:1px solid var(--border);
             border-radius:10px; padding:10px 12px; margin-bottom:14px; }
  .filters label { color:var(--ink-2); font-size:12px; }
  select, input[type=search], input[type=range] {
    font:inherit; color:var(--ink); background:var(--page);
    border:1px solid var(--grid); border-radius:6px; padding:5px 8px; }
  input[type=search] { min-width:200px; }
  .count { margin-left:auto; color:var(--muted); font-size:12px; }
  .tblwrap { overflow-x:auto; background:var(--surface-1);
             border:1px solid var(--border); border-radius:10px; }
  table { border-collapse:collapse; width:100%; min-width:900px; }
  th { text-align:left; font-size:12px; color:var(--ink-2); font-weight:600;
       padding:10px 10px; border-bottom:1px solid var(--grid); cursor:pointer;
       white-space:nowrap; user-select:none; position:sticky; top:0;
       background:var(--surface-1); }
  th .dir { color:var(--accent); }
  td { padding:9px 10px; border-bottom:1px solid var(--grid); vertical-align:top; }
  td.num, th.num { text-align:right; font-variant-numeric:tabular-nums; }
  tr.row { cursor:pointer; }
  tr.row:hover td { background:rgba(42,120,214,0.06); }
  .addr { font-weight:600; }
  .addr small { display:block; color:var(--muted); font-weight:400; }
  .scorebar { display:inline-flex; align-items:center; gap:8px; }
  .scorebar .bar { width:56px; height:6px; border-radius:4px; background:var(--grid);
                   overflow:hidden; flex:none; }
  .scorebar .bar i { display:block; height:100%; background:var(--accent);
                     border-radius:4px; }
  .pill { display:inline-block; font-size:11px; padding:1px 8px; border-radius:99px;
          border:1px solid var(--grid); color:var(--ink-2); white-space:nowrap; }
  .sev { display:inline-flex; align-items:center; gap:5px; font-size:12px;
         white-space:nowrap; }
  .dot { width:8px; height:8px; border-radius:50%; flex:none; }
  .sev-high  .dot { background:var(--critical); }
  .sev-medium .dot { background:var(--serious); }
  .sev-info  .dot { background:var(--muted); }
  tr.detail td { background:var(--page); padding:16px 18px; }
  .dgrid { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr));
           gap:18px; }
  .dcard h3 { margin:0 0 8px; font-size:13px; text-transform:uppercase;
              letter-spacing:.04em; color:var(--ink-2); }
  .kv { margin:0; } .kv div { display:flex; gap:8px; padding:2px 0; }
  .kv dt { color:var(--ink-2); min-width:170px; flex:none; }
  .kv dd { margin:0; font-variant-numeric:tabular-nums; }
  .flag { margin:0 0 8px; }
  .flag b { font-weight:600; }
  .flag p { margin:2px 0 0 13px; color:var(--ink-2); font-size:12.5px; }
  .chk { list-style:none; margin:0; padding:0; }
  .chk li { padding:4px 0 4px 24px; position:relative; font-size:12.5px; }
  .chk li::before { position:absolute; left:0; top:4px; }
  .chk li.auto::before { content:"✓"; color:var(--good-text); font-weight:700; }
  .chk li.manual::before { content:"☐"; color:var(--muted); }
  .chk .sec { font-weight:600; color:var(--ink); padding-left:0; margin-top:8px; }
  .chk .sec::before { content:""; }
  a { color:var(--accent-deep); }
  .pos { color:var(--good-text); } .neg { color:var(--critical); }
  .disclaimer { margin-top:24px; color:var(--muted); font-size:12px;
                border-top:1px solid var(--grid); padding-top:12px; }
</style>
<div class="wrap">
  <h1>__TITLE__</h1>
  <p class="sub">Generated __DATE__ · source: taxsales.lgbs.com · all values are estimates for screening only — verify before bidding.</p>
  <div class="tiles" id="tiles"></div>
  <div class="filters">
    <label>Sale type <select id="fType"><option value="">All</option></select></label>
    <label>Property class <select id="fClass"><option value="">All</option></select></label>
    <label>Min score <input id="fScore" type="range" min="0" max="100" value="0" step="5">
      <span id="fScoreV">0</span></label>
    <label><input id="fUpcoming" type="checkbox"> scheduled sale only</label>
    <label><input id="fConflict" type="checkbox"> CAD/class redemption conflict</label>
    <input id="fSearch" type="search" placeholder="Search address, cause #, account…">
    <span class="count" id="count"></span>
  </div>
  <div class="tblwrap"><table>
    <thead><tr>
      <th data-k="score" class="num">Score <span class="dir"></span></th>
      <th data-k="address">Property <span class="dir"></span></th>
      <th data-k="class_label">Class <span class="dir"></span></th>
      <th data-k="sale_type">Sale <span class="dir"></span></th>
      <th data-k="sale_date">Sale date <span class="dir"></span></th>
      <th data-k="minimum_bid" class="num">Min bid <span class="dir"></span></th>
      <th data-k="assessed_value" class="num">Adjudged <span class="dir"></span></th>
      <th data-k="dcad_value" class="num">CAD value <span class="dir"></span></th>
      <th data-k="equity_ratio" class="num">Equity× <span class="dir"></span></th>
      <th data-k="land_sqft" class="num">Lot sq ft <span class="dir"></span></th>
      <th data-k="redemption">Redemption <span class="dir"></span></th>
      <th data-k="risk">Risk <span class="dir"></span></th>
    </tr></thead>
    <tbody id="tbody"></tbody>
  </table></div>
  <p class="disclaimer">Not legal, tax, or investment advice. Redemption periods come from the
  DCAD exemption record where one was matched (basis is shown per property) and otherwise are
  inferred from PTAD class codes; note that §34.21 tests homestead/ag status as of the date the
  tax SUIT was filed, while the CAD data here is the current roll — verify the exemption history
  before relying on it. The "buildable signal" uses a configurable square-footage assumption, not
  a sourced zoning minimum; confirm the district minimum lot area with the city. Deed is without
  warranty (Tex. Tax Code §34.01); obtain the §34.015 bidder statement before sale day. Estimated
  rents/values are heuristics until replaced by comps or an AVM.</p>
</div>
<script>
const DATA = __DATA__;
const fmt$ = n => n==null ? "—" : "$" + Math.round(n).toLocaleString();
const esc = s => String(s??"").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

for (const p of DATA) {
  p._addr = p.prop_address_one || "(no situs address)";
  p._search = [p._addr, p.prop_city, p.cause_nbr, p.account_nbr, p.legal_desc_s].join(" ").toLowerCase();
  p._high = p.flags.filter(f=>f.severity==="high").length;
  p._med = p.flags.filter(f=>f.severity==="medium").length;
  p._saleTs = p.sale_date_only ? Date.parse(p.sale_date_only) : null;
}

function tiles(rows){
  const upcoming = rows.filter(p=>p._saleTs && p._saleTs >= Date.now()-86400000);
  const eq = rows.map(p=>p.metrics.equity_ratio).filter(x=>x>0).sort((a,b)=>a-b);
  const med = eq.length? eq[Math.floor(eq.length/2)] : 0;
  const strong = rows.filter(p=>p.score>=70).length;
  const cadN = rows.filter(p=>p.dcad).length;
  const conflict = rows.filter(p=>p.redemption.contradicts_class).length;
  document.getElementById("tiles").innerHTML = [
    [rows.length.toLocaleString(), "properties in view"],
    [upcoming.length.toLocaleString(), "with a scheduled sale"],
    [strong.toLocaleString(), "score ≥ 70"],
    [med.toFixed(2)+"×", "median equity ratio"],
    [cadN.toLocaleString(), "with a DCAD record"],
    [conflict.toLocaleString(), "CAD/class redemption conflicts"],
    [fmt$(rows.reduce((s,p)=>s+p.metrics.minimum_bid,0)), "total minimum bids"],
  ].map(([v,l])=>`<div class="tile"><div class="v">${v}</div><div class="l">${l}</div></div>`).join("");
}

const sels = { type: document.getElementById("fType"), cls: document.getElementById("fClass") };
[...new Set(DATA.map(p=>p.sale_type))].sort().forEach(v=>sels.type.add(new Option(v,v)));
[...new Set(DATA.map(p=>p.class_label))].sort().forEach(v=>sels.cls.add(new Option(v,v)));

let sortKey = "score", sortDir = -1, open = null;
const keyFns = {
  score: p=>p.score, address: p=>p._addr, class_label: p=>p.class_label,
  sale_type: p=>p.sale_type, sale_date: p=>p._saleTs ?? -Infinity,
  minimum_bid: p=>p.metrics.minimum_bid, assessed_value: p=>p.metrics.assessed_value,
  dcad_value: p=>p.metrics.dcad_market_value ?? -Infinity,
  land_sqft: p=>p.metrics.land_sqft ?? -Infinity,
  equity_ratio: p=>p.metrics.equity_ratio, redemption: p=>p.redemption.period,
  risk: p=>p._high*10+p._med,
};

function filtered(){
  const t = sels.type.value, c = sels.cls.value,
        s = +document.getElementById("fScore").value,
        up = document.getElementById("fUpcoming").checked,
        cf = document.getElementById("fConflict").checked,
        q = document.getElementById("fSearch").value.trim().toLowerCase();
  return DATA.filter(p =>
    (!t || p.sale_type===t) && (!c || p.class_label===c) && p.score>=s &&
    (!up || (p._saleTs && p._saleTs >= Date.now()-86400000)) &&
    (!cf || p.redemption.contradicts_class) &&
    (!q || p._search.includes(q)));
}

function detailHTML(p){
  const m = p.metrics, r = p.redemption;
  const links = [];
  if (p.geometry && p.geometry.coordinates) {
    const [lon,lat] = p.geometry.coordinates;
    links.push(`<a target="_blank" rel="noopener" href="https://www.google.com/maps?q=${lat},${lon}">Map</a>`);
    links.push(`<a target="_blank" rel="noopener" href="https://www.google.com/maps?q&layer=c&cbll=${lat},${lon}">Street View</a>`);
  }
  links.push(`<a target="_blank" rel="noopener" href="https://www.dallascad.org/SearchAcct.aspx">DCAD (acct ${esc(p.account_nbr)})</a>`);
  links.push(`<a target="_blank" rel="noopener" href="https://dallas.tx.publicsearch.us/">Deed records</a>`);
  links.push(`<a target="_blank" rel="noopener" href="https://dallas.texas.sheriffsaleauctions.com">Auction site</a>`);

  const flags = p.flags.map(f=>`<div class="flag"><span class="sev sev-${f.severity}"><span class="dot"></span><b>${esc(f.label)}</b> <span class="pill">${f.severity}</span></span><p>${esc(f.detail)}</p></div>`).join("");

  let lastSec = "", chk = "";
  for (const it of p.checklist) {
    if (it.section !== lastSec) { chk += `<li class="sec">${esc(it.section)}</li>`; lastSec = it.section; }
    chk += `<li class="${it.status}">${esc(it.text)}${it.link?` — <a target="_blank" rel="noopener" href="${esc(it.link)}">open</a>`:""}</li>`;
  }

  const profitCls = m.est_profit_quick_sale >= 0 ? "pos" : "neg";
  const d = p.dcad;
  const yesno = v => v ? "<b>YES</b>" : "no";
  const cad = !d ? `<div class="dcard"><h3>DCAD record</h3><p style="color:var(--muted)">
      No DCAD appraisal-roll record matched account ${esc(p.account_nbr)} — every field below the
      adjudged value is unverified. Drop a row in <code>data/dcad/manual/*.csv</code> to fill it in
      by hand.</p></div>`
    : `<div class="dcard"><h3>DCAD record</h3><dl class="kv">
      <div><dt>Current market value</dt><dd>${m.dcad_market_value==null?"—":fmt$(m.dcad_market_value)}
        ${m.dcad_market_value_year?`<span class="pill">${esc(m.dcad_market_value_year)}</span>`:""}
        ${m.dcad_value_ratio?` · ${m.dcad_value_ratio.toFixed(2)}× the adjudged value`:""}</dd></div>
      <div><dt>Equity× on CAD value</dt><dd>${m.current_equity_ratio==null?"—":m.current_equity_ratio.toFixed(2)+"×"}</dd></div>
      <div><dt>Land size</dt><dd>${m.land_sqft==null
          ? (d.land_area_raw?`${Math.round(d.land_area_raw).toLocaleString()} ${esc(d.land_area_uom||"")} (unit unconfirmed)`:"—")
          : `${Math.round(m.land_sqft).toLocaleString()} sq ft${m.land_acres?` · ${m.land_acres.toFixed(3)} ac`:""}`}</dd></div>
      <div><dt>Buildable signal</dt><dd>${esc(m.buildable_signal||"—")}
        <span class="pill">threshold is an assumption</span></dd></div>
      <div><dt>Zoning (CAD label)</dt><dd style="font-size:12px">${esc(d.land_zoning||"—")}</dd></div>
      <div><dt>Homestead exemption</dt><dd>${yesno(d.homestead_exemption)}${d.homestead_eff_date?` (eff. ${esc(d.homestead_eff_date)})`:""}</dd></div>
      <div><dt>Ag / open-space</dt><dd>${yesno(d.ag_exemption)}</dd></div>
      <div><dt>All exemptions</dt><dd>${esc((d.exemptions||[]).join(", ")||"none")}</dd></div>
      <div><dt>Year built</dt><dd>${d.year_built||"— (no structure on record)"}</dd></div>
      <div><dt>Living area</dt><dd>${d.living_area_sqft?d.living_area_sqft.toLocaleString()+" sq ft":"—"}</dd></div>
      <div><dt>Owner of record</dt><dd>${esc(d.owner_name||"—")}</dd></div>
      <div><dt>Deed transfer</dt><dd>${esc(d.deed_transfer_date||"—")}</dd></div>
      <div><dt>CAD legal</dt><dd style="font-size:12px">${esc(d.dcad_legal_desc||"—")}</dd></div>
      <div><dt>Source</dt><dd>${esc(d.dcad_source||"—")} bulk roll</dd></div>
    </dl></div>`;
  return `<div class="dgrid">
    <div class="dcard"><h3>Economics</h3><dl class="kv">
      <div><dt>Assessed / adjudged value</dt><dd>${fmt$(m.assessed_value)}</dd></div>
      <div><dt>Minimum bid</dt><dd>${fmt$(m.minimum_bid)}</dd></div>
      <div><dt>Est. post-judgment taxes</dt><dd>${fmt$(m.est_post_judgment_taxes)}</dd></div>
      <div><dt>All-in (+ quiet title)</dt><dd>${fmt$(m.all_in_cost)} (${fmt$(m.all_in_with_quiet_title)})</dd></div>
      <div><dt>Est. quick-sale value</dt><dd>${fmt$(m.est_quick_sale_value)}</dd></div>
      <div><dt>Est. flip margin</dt><dd class="${profitCls}">${fmt$(m.est_profit_quick_sale)}</dd></div>
      <div><dt>Est. monthly rent</dt><dd>${m.est_monthly_rent?fmt$(m.est_monthly_rent):"n/a (unimproved)"}</dd></div>
      <div><dt>Gross rental yield</dt><dd>${m.gross_rental_yield?(m.gross_rental_yield*100).toFixed(1)+"%":"—"}</dd></div>
      <div><dt>If redeemed year 1</dt><dd class="pos">+${fmt$(r.redeem_yr1_profit)} (25% premium)</dd></div>
      <div><dt>Redemption period</dt><dd>${esc(r.period)} · likelihood ${esc(r.likelihood)}<br>
        <span style="color:var(--ink-2);font-size:12px">basis: ${esc(r.basis||"class code (inferred)")}${
          r.contradicts_class?` — <b>conflicts with the class-code guess of ${esc(r.class_period)}</b>`:""}</span></dd></div>
    </dl>
    <h3 style="margin-top:14px">Case</h3><dl class="kv">
      <div><dt>Cause</dt><dd>${esc(p.cause_nbr)} (court ${esc(p.court_nbr||"—")})</dd></div>
      <div><dt>Style</dt><dd>${esc(p.case_style||"—")}</dd></div>
      <div><dt>Judgment date</dt><dd>${esc(p.judgment_date||"—")} (${m.years_since_judgment} yrs ago)</dd></div>
      <div><dt>School district</dt><dd>${esc(p.school_district||"—")}</dd></div>
      <div><dt>Legal</dt><dd style="font-size:12px">${esc(p.legal_desc_s||"")}</dd></div>
    </dl>
    <p>${links.join(" · ")}</p></div>
    ${cad}
    <div class="dcard"><h3>Risk flags</h3>${flags}</div>
    <div class="dcard"><h3>Due-diligence checklist</h3><ul class="chk">${chk}</ul></div>
  </div>`;
}

function render(){
  const rows = filtered().sort((a,b)=>{
    const fa=keyFns[sortKey](a), fb=keyFns[sortKey](b);
    return (fa<fb?-1:fa>fb?1:0)*sortDir;
  });
  tiles(rows);
  document.getElementById("count").textContent = rows.length + " of " + DATA.length;
  document.querySelectorAll("th").forEach(th=>{
    th.querySelector(".dir").textContent = th.dataset.k===sortKey ? (sortDir<0?"▼":"▲") : "";
  });
  const html = rows.slice(0,400).map(p=>{
    const risk = `<span class="sev sev-${p._high?"high":p._med?"medium":"info"}"><span class="dot"></span>${p._high} high / ${p._med} med</span>`;
    return `<tr class="row" data-uid="${p.uid}">
      <td class="num"><span class="scorebar"><span class="bar"><i style="width:${p.score}%"></i></span>${p.score}</span></td>
      <td><span class="addr">${esc(p._addr)}<small>${esc(p.prop_city)} ${esc(p.prop_zipcode)} · acct ${esc(p.account_nbr)}</small></span></td>
      <td>${esc(p.class_label)}</td>
      <td><span class="pill">${esc(p.sale_type)}</span></td>
      <td>${p.sale_date_only ? esc(p.sale_date_only) : "—"}</td>
      <td class="num">${fmt$(p.metrics.minimum_bid)}</td>
      <td class="num">${fmt$(p.metrics.assessed_value)}</td>
      <td class="num">${p.metrics.dcad_market_value==null?"—":fmt$(p.metrics.dcad_market_value)}</td>
      <td class="num">${p.metrics.equity_ratio.toFixed(2)}</td>
      <td class="num">${p.metrics.land_sqft==null?"—":Math.round(p.metrics.land_sqft).toLocaleString()}</td>
      <td>${esc(p.redemption.period)}${p.redemption.contradicts_class?` <span class="pill" title="CAD exemption record disagrees with the class-code guess">CAD conflict</span>`:""}</td>
      <td>${risk}</td>
    </tr>` + (open===p.uid ? `<tr class="detail"><td colspan="12">${detailHTML(p)}</td></tr>` : "");
  }).join("");
  document.getElementById("tbody").innerHTML = html ||
    `<tr><td colspan="12" style="text-align:center;color:var(--muted);padding:32px">No properties match the filters.</td></tr>`;
}

document.querySelectorAll("th").forEach(th=>th.addEventListener("click",()=>{
  const k = th.dataset.k;
  if (sortKey===k) sortDir*=-1; else { sortKey=k; sortDir = (k==="address"||k==="class_label"||k==="sale_type")?1:-1; }
  render();
}));
document.getElementById("tbody").addEventListener("click",e=>{
  if (e.target.closest("a")) return;
  const tr = e.target.closest("tr.row"); if (!tr) return;
  const uid = +tr.dataset.uid; open = (open===uid)? null : uid; render();
});
for (const id of ["fType","fClass","fUpcoming","fConflict","fSearch"])
  document.getElementById(id).addEventListener("input",render);
document.getElementById("fScore").addEventListener("input",e=>{
  document.getElementById("fScoreV").textContent=e.target.value; render();});
render();
</script>
"""


def _slim(p: dict) -> dict:
    """Strip bulky fields the report doesn't need (FAQ blobs, long legal text)."""
    keep = ["uid", "sale_type", "status", "sale_date_only", "cause_nbr", "court_nbr",
            "case_style", "judgment_date", "account_nbr", "prop_address_one",
            "prop_city", "prop_zipcode", "school_district", "class_code",
            "legal_desc_s", "geometry", "metrics", "redemption", "flags", "score",
            "class_group", "class_label", "checklist", "dcad"]
    return {k: p.get(k) for k in keep}


def render_html(properties: list[dict], county: str) -> str:
    title = f"Tax Sale Review — {county.title()}"
    data = json.dumps([_slim(p) for p in properties], separators=(",", ":"))
    data = data.replace("<", "\\u003c")  # keep </script> in data from breaking the page
    return (TEMPLATE
            .replace("__TITLE__", title)
            .replace("__DATE__", date.today().isoformat())
            .replace("__DATA__", data))
