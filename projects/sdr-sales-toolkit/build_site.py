"""Builds the SDR Sales Toolkit website (one page, six tabs) from data.py. Run: python build_site.py OUT.html"""
import json, sys
from data import *
from build_xlsx import SEQ, TEMPLATES, CALL_SCRIPT, OBJECTIONS, QUESTIONS, RUBRIC, SCORES

pros = []
for p in PROSPECTS:
    cp, sp, chp, s, t = icp_score(p)
    name, cat, city, site, mkt, qc, off, scale = p
    ch = [n for n, v in zip(["Own site", "Marketplaces", "Quick commerce", "Offline stores"], [site, mkt, qc, off]) if v]
    pros.append(dict(n=name, c=cat, city=city, ch=ch, sc=scale, s=s, t=t, p1=PERSONAS[cat][0], a=ANGLES[cat]))
pros.sort(key=lambda x: -x["s"])
D = dict(
    pros=pros, seq=SEQ, tpl=TEMPLATES, call=CALL_SCRIPT, obj=OBJECTIONS,
    inputs=[dict(k=k, l=l, v=v, f=f, s=s) for k, l, v, f, s in CALC_INPUTS],
    q=QUESTIONS, rub=RUBRIC, w=WEIGHTS,
    leads=[dict(n=l[0], c=l[1], city=l[2], o=l[3], b=l[4:8], note=l[8]) for l in LEADS],
    fw=FUNNEL_WEEKS, ft=FUNNEL_TARGETS,
    vend=COMP_VENDORS, comp=COMP_ROWS, scores=SCORES, bc=BATTLECARD, src=COMP_SOURCES,
)

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SDR Sales Toolkit</title>
<meta name="claude:search" content="A six-part sales development toolkit for selling post-purchase logistics software to Indian D2C brands. Visitors browse a scored prospect list, an outbound email and call sequence, an interactive RTO savings calculator, a BANT lead scoring sheet, a 12-week SDR funnel tracker and a competitor battlecard. Clean newspaper-style layout with red accents and tabbed sections.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: a sales desk's working binder, clear and practical
   IDEA: a weekly leader page with six tabbed sections
   PICTURE: each tab opens on its working tool (table, sequence, live calculator, funnel bars)
   COLOUR and TYPE: white, ink, red tab, slate panels; Source Serif 4 titles, Inter text
   LAYOUT: red tab top left, title full width, tab row, panels divided by rules */
:root{color-scheme:light dark;--bg:light-dark(#fff,#10191e);--ink:light-dark(#121212,#e9eef1);--mut:light-dark(#555,#9fb0b9);--red:#e3120b;--sl:light-dark(#2e6f8e,#7fb6d1);--pan:light-dark(#e3ecf0,#172630);--rule:light-dark(#d5dde1,#2a3a44)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Source Serif 4",Georgia,serif;line-height:1.1;text-wrap:balance;margin:0 0 .4em}
.band{padding:clamp(20px,3vw,40px) max(5vw,16px);max-width:1240px;margin:0 auto}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);vertical-align:top}th{font-weight:600;color:var(--mut);font-size:13px}td.n,th.n{text-align:right;white-space:nowrap}
.small{font-size:13px;color:var(--mut)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--rule)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--mut)}.stack td:empty{display:none}}
</style><script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script></head><body>

<style>.top{border-bottom:1px solid var(--rule)}.tab0{display:inline-block;background:var(--red);color:#fff;font-weight:600;font-size:13px;padding:4px 10px;margin-bottom:14px}.top h1{font-size:clamp(30px,4.4vw,48px)}.top p{max-width:72ch;color:var(--mut);margin:.3em 0 0}
nav{display:flex;gap:4px;flex-wrap:wrap;margin-top:18px}nav a{color:var(--ink);text-decoration:none;padding:10px 14px;min-height:44px;border:1px solid var(--rule);font-weight:500;font-size:15px}nav a[aria-current]{background:var(--ink);color:var(--bg);border-color:var(--ink)}nav a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid var(--sl);outline-offset:2px}</style>
<header class="band top">
<span class="tab0">Sales development practice projects</span>
<h1>Six tools an SDR uses to sell post-purchase logistics software to Indian D2C brands</h1>
<p>Built by Aditya Kushwaha for a Sales Development Representative role. Market figures are from public sources named on each tab; brand details are estimates and the leads and funnel are sample data.</p>
<nav id="nav"><a href="#prospects">1. Prospect list</a><a href="#outreach">2. Outreach plan</a><a href="#calculator">3. RTO savings calculator</a><a href="#lead-scoring">4. Discovery and lead scoring</a><a href="#funnel">5. Funnel tracker</a><a href="#competitors">6. Competitor comparison</a></nav>
</header>

<style>.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:var(--rule);border:1px solid var(--rule);margin:14px 0 20px}.kpis div{background:var(--bg);padding:12px 14px}.kpis b{display:block;font-family:"Source Serif 4",serif;font-size:clamp(24px,3vw,32px);line-height:1.1}.kpis span{font-size:13px;color:var(--mut)}
.tool{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0 12px}.tool input,.tool select{font:16px Inter,sans-serif;padding:8px 10px;min-height:44px;border:1px solid var(--rule);background:var(--bg);color:var(--ink)}
.tier{display:inline-block;font-weight:600;font-size:12px;padding:2px 7px;color:#fff}.tA{background:var(--red)}.tB{background:var(--sl)}.tC{background:#8a9aa3}
.bar{height:8px;background:var(--pan);margin-top:4px}.bar i{display:block;height:100%;background:var(--sl)}
section[hidden]{display:none}.lede{max-width:72ch}</style>
<main class="band">
<section id="s-prospects"><h2>Which D2C brands to call first</h2><p class="lede">30 Indian D2C brands scored on how much RTO pain their category carries, their size and how many sales channels they ship from. Brands named as ClickPost customers in its job description are left out.</p><div class="kpis" id="pk"></div>
<div class="tool"><input id="pq" type="search" placeholder="Search brand or category" aria-label="Search"><select id="pt" aria-label="Tier"><option value="">All tiers</option><option>A</option><option>B</option><option>C</option></select></div>
<div class="scroll"><table class="stack"><thead><tr><th>Brand</th><th>Category</th><th>Channels (est.)</th><th class="n">ICP score</th><th>Tier</th><th>Call first</th><th>Opening angle</th></tr></thead><tbody id="pb"></tbody></table></div>
<p class="small">Score = category RTO band points (max 40) + scale points (Large 30, Mid 22, Emerging 12) + 7.5 per channel. Tier A 75+, B 60-74.9. Category RTO bands: Base.com, Average RTO Rate in India by Category, 2026. Channels and scale are estimates; check them before outreach.</p></section>

<section id="s-outreach" hidden><h2>A 3-week sequence: 12 touches across email, LinkedIn and calls</h2><p class="lede">Built for two people per account (the primary persona from the prospect list, plus a second one from day 8). The goal of every touch is a booked meeting, not a full pitch.</p><div class="kpis" id="ok"></div>
<div class="scroll"><table class="stack"><thead><tr><th class="n">Day</th><th>Channel</th><th>Step</th><th>Persona</th><th>Objective</th></tr></thead><tbody id="ob"></tbody></table></div>
<h3 style="margin-top:28px">Templates</h3><div id="ot"></div><h3 style="margin-top:28px">Cold call script</h3><div class="scroll"><table class="stack"><thead><tr><th>Stage</th><th>What to say</th></tr></thead><tbody id="oc"></tbody></table></div>
<h3 style="margin-top:28px">Objection handling</h3><div class="scroll"><table class="stack"><thead><tr><th>Objection</th><th>Response</th></tr></thead><tbody id="oo"></tbody></table></div></section>

<style>.calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:28px;align-items:start}@media(max-width:820px){.calc{grid-template-columns:1fr}}
.inp label{display:grid;grid-template-columns:1fr 120px;gap:10px;align-items:center;padding:7px 0;border-bottom:1px solid var(--rule);font-size:14px}.inp input{font:16px Inter,sans-serif;padding:8px;min-height:44px;border:1px solid var(--rule);background:var(--bg);color:var(--ink);text-align:right;width:100%}
.res{background:var(--pan);padding:20px}.big{font-family:"Source Serif 4",serif;font-size:clamp(40px,6vw,64px);line-height:1;color:var(--red)}.cmp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}.cmp div{background:var(--bg);padding:12px}.cmp b{font-size:20px}
button{font:500 15px Inter,sans-serif;min-height:44px;padding:8px 14px;border:1px solid var(--ink);background:var(--bg);color:var(--ink);cursor:pointer}</style>
<section id="s-calculator" hidden><h2>What failed deliveries cost a D2C brand each month</h2><p class="lede">Change any input. The calculator counts shipping on returned COD and prepaid orders plus COD fees, and shows what changes if COD RTO falls and some COD orders move to prepaid.</p>
<div class="calc"><div class="inp" id="ci"></div><div class="res" id="cr"></div></div>
<p class="small" id="cs"></p></section>

<style>.sl{display:flex;gap:6px;align-items:center}.sl select{font:15px Inter,sans-serif;min-height:40px;padding:4px;border:1px solid var(--rule);background:var(--bg);color:var(--ink)}.d-sql{color:var(--red);font-weight:600}.d-nur{color:var(--sl);font-weight:600}</style>
<section id="s-lead-scoring" hidden><h2>Discovery questions and a BANT score that decides the next step</h2><p class="lede">12 discovery questions mapped to Budget, Authority, Need and Timing. Each lead gets 0-5 on each; 70+ goes to the Account Executive, 50-69 is nurtured. The 25 leads below are fictional samples; change any score to see the decision move.</p><div class="kpis" id="lk"></div>
<div class="scroll"><table class="stack"><thead><tr><th>Lead (fictional)</th><th>Category</th><th>Budget</th><th>Authority</th><th>Need</th><th>Timing</th><th class="n">Score</th><th>Decision</th><th>Note</th></tr></thead><tbody id="lb"></tbody></table></div>
<h3 style="margin-top:28px">Discovery questions</h3><ol id="lq"></ol><h3>Scoring guide</h3><div class="scroll"><table class="stack"><thead><tr><th>Criterion</th><th class="n">Weight</th><th>How to score 0-5</th></tr></thead><tbody id="lr"></tbody></table></div></section>

<section id="s-funnel" hidden><h2>One SDR's first 12 weeks, from 3,165 dials to 38 qualified meetings</h2><p class="lede">Sample data for a ramping SDR, tracked the way the role's KPIs are set: calls, connects, meetings booked and held, and SQLs the Account Executive accepts.</p><div class="kpis" id="fk"></div>
<div id="ff"></div><h3 style="margin-top:28px">Meetings booked each week vs target</h3><div id="fw"></div>
<div class="scroll" style="margin-top:20px"><table><thead><tr><th>Week</th><th class="n">Emails</th><th class="n">LinkedIn</th><th class="n">Dials</th><th class="n">Connects</th><th class="n">Conversations</th><th class="n">Booked</th><th class="n">Held</th><th class="n">SQLs</th></tr></thead><tbody id="ft"></tbody></table></div></section>

<section id="s-competitors" hidden><h2>Where ClickPost sits against aggregators and global tracking tools</h2><p class="lede">An SDR's view of the market: what each option is, who it suits, and what to say when a prospect already uses it.</p>
<div class="scroll"><table class="stack"><thead id="ch"></thead><tbody id="cb"></tbody></table></div>
<h3 style="margin-top:28px">Fit scores for a mid-size Indian D2C brand (my assessment, 1-5)</h3><div id="cf"></div>
<h3 style="margin-top:28px">Battlecard</h3><div class="scroll"><table class="stack"><thead><tr><th>Prospect uses</th><th>Situation</th><th>What to say</th></tr></thead><tbody id="cbc"></tbody></table></div>
<h3 style="margin-top:28px">Sources</h3><ul id="csrc" class="small"></ul></section>
</main>
<footer class="band small" style="border-top:1px solid var(--rule)">Aditya Kushwaha · MBA (Finance), Christ University · Workbooks for every tab are on GitHub: github.com/adityakushwahagzpa-design</footer>

<script>{
const D=__DATA__;
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN'),num=n=>Math.round(n).toLocaleString('en-IN'),pct=(n,d=1)=>(n*100).toFixed(d)+'%',lakh=n=>'₹'+(n/1e5).toFixed(2)+' lakh';
const kp=(el,a)=>{$(el).innerHTML=a.map(([b,s])=>`<div><b>${esc(b)}</b><span>${esc(s)}</span></div>`).join('')};
// 1 prospects
const cnt=t=>D.pros.filter(p=>p.t===t).length;
kp('pk',[[D.pros.length,'brands scored'],[cnt('A'),'Tier A: call this week'],[cnt('B'),'Tier B'],[cnt('C'),'Tier C'],[D.pros[0].n,'top score, '+D.pros[0].s]]);
const drawP=()=>{const q=$('pq').value.toLowerCase(),t=$('pt').value;$('pb').innerHTML=D.pros.filter(p=>(!t||p.t===t)&&(p.n+' '+p.c).toLowerCase().includes(q)).map(p=>`<tr><td><b>${esc(p.n)}</b><div class="small">${esc(p.city)} · ${esc(p.sc)}</div></td><td>${esc(p.c)}</td><td>${esc(p.ch.join(', '))}</td><td class="n">${p.s.toFixed(1)}<div class="bar"><i style="width:${p.s}%"></i></div></td><td><span class="tier t${p.t}">${p.t}</span></td><td>${esc(p.p1)}</td><td>${esc(p.a)}</td></tr>`).join('')||'<tr><td colspan="7">No brands match.</td></tr>'};
$('pq').addEventListener('input',drawP);$('pt').addEventListener('change',drawP);drawP();
// 2 outreach
const chc=c=>D.seq.filter(s=>s[1]===c).length;
kp('ok',[[D.seq.length,'touches per contact'],['21 days','sequence length'],[chc('Email')+' / '+chc('LinkedIn')+' / '+chc('Call'),'email / LinkedIn / call'],['720','touches for 30 accounts × 2 contacts'],['48','touches a working day']]);
$('ob').innerHTML=D.seq.map(s=>`<tr><td class="n">${s[0]}</td><td>${esc(s[1])}</td><td>${esc(s[2])}</td><td>${esc(s[3])}</td><td>${esc(s[4])}</td></tr>`).join('');
$('ot').innerHTML=D.tpl.map(t=>`<details style="border-bottom:1px solid var(--rule);padding:10px 0"><summary style="cursor:pointer;font-weight:600">${esc(t[0])} · ${esc(t[1])}${t[2]?' · '+esc(t[2]):''}</summary><p style="white-space:pre-wrap;max-width:72ch">${esc(t[3])}</p><button data-c="${esc(t[3])}">Copy</button></details>`).join('');
$('ot').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;navigator.clipboard.writeText(b.dataset.c).then(()=>{b.textContent='Copied'},()=>{b.textContent='Select the text to copy'})});
$('oc').innerHTML=D.call.map(c=>`<tr><td><b>${esc(c[0])}</b></td><td>${esc(c[1])}</td></tr>`).join('');
$('oo').innerHTML=D.obj.map(c=>`<tr><td><b>${esc(c[0])}</b></td><td>${esc(c[1])}</td></tr>`).join('');
// 3 calculator
const V={};D.inputs.forEach(i=>V[i.k]=i.v);
const isP=f=>f.includes('%');
$('ci').innerHTML=D.inputs.map(i=>`<label for="i-${i.k}"><span>${esc(i.l)}</span><input id="i-${i.k}" type="number" inputmode="decimal" step="${isP(i.f)?0.5:1}" value="${isP(i.f)?+(i.v*100).toFixed(2):i.v}"></label>`).join('')+'<p><button id="creset">Reset to defaults</button></p>';
const run=()=>{const o=V.orders,cod=o*V.cod_share,pre=o-cod,rb=cod*V.cod_rto+pre*V.pre_rto,cod2=o*Math.max(0,V.cod_share-V.shift_prepaid),pre2=o-cod2,rs=cod2*Math.max(0,V.cod_rto-V.cut_cod_rto)+pre2*V.pre_rto;
const cb=rb*V.rto_cost+cod*V.cod_fee,cs=rs*V.rto_cost+cod2*V.cod_fee,sv=cb-cs;
$('cr').innerHTML=`<div class="small">Monthly saving</div><div class="big">${inr(sv)}</div><div style="margin-top:6px"><b>${lakh(sv*12)}</b> a year · <b>${num(rb-rs)}</b> more orders delivered a month, worth ${inr((rb-rs)*V.aov)} in sales</div>
<div class="cmp"><div><div class="small">Today</div><b>${pct(rb/o)}</b> RTO<div class="small">${num(rb)} returned orders · ${inr(cb)} a month · ${inr(cb/(o-rb))} per delivered order</div></div><div><div class="small">After changes</div><b>${pct(rs/o)}</b> RTO<div class="small">${num(rs)} returned orders · ${inr(cs)} a month · ${inr(cs/(o-rs))} per delivered order</div></div></div>`};
D.inputs.forEach(i=>$('i-'+i.k).addEventListener('input',e=>{const x=parseFloat(e.target.value);if(isNaN(x))return;V[i.k]=isP(i.f)?x/100:x;run()}));
$('creset').addEventListener('click',()=>{D.inputs.forEach(i=>{V[i.k]=i.v;$('i-'+i.k).value=isP(i.f)?+(i.v*100).toFixed(2):i.v});run()});run();
$('cs').innerHTML='Defaults and sources: '+D.inputs.map(i=>esc(i.l)+': '+esc(i.s)).join(' · ')+'. Leaves out lost margin, blocked stock and the software fee. An illustration, not a quote.';
// 4 lead scoring
const W=D.w.map(w=>w[1]),sc=b=>Math.round((b[0]*W[0]+b[1]*W[1]+b[2]*W[2]+b[3]*W[3])/5*1000)/10,dec=s=>s>=70?['SQL - book AE demo','d-sql']:s>=50?['Nurture','d-nur']:['Disqualify',''];
const drawL=()=>{const ss=D.leads.map(l=>sc(l.b)),dd=ss.map(s=>dec(s)[0]);kp('lk',[[D.leads.length,'sample leads'],[dd.filter(d=>d.startsWith('SQL')).length,'SQLs to book with the AE'],[dd.filter(d=>d==='Nurture').length,'to nurture'],[dd.filter(d=>d==='Disqualify').length,'disqualified for now']]);
$('lb').innerHTML=D.leads.map((l,i)=>{const s=ss[i],[d,c]=dec(s);return `<tr><td><b>${esc(l.n)}</b><div class="small">${esc(l.city)} · ${esc(l.o)} orders a month</div></td><td>${esc(l.c)}</td>${l.b.map((v,j)=>`<td><select data-i="${i}" data-j="${j}" aria-label="${D.w[j][0]}">${[0,1,2,3,4,5].map(n=>`<option${n===v?' selected':''}>${n}</option>`).join('')}</select></td>`).join('')}<td class="n"><b>${s.toFixed(1)}</b></td><td class="${c}">${d}</td><td class="small">${esc(l.note)}</td></tr>`}).join('')};
$('lb').addEventListener('change',e=>{const t=e.target;D.leads[+t.dataset.i].b[+t.dataset.j]=+t.value;drawL()});drawL();
$('lq').innerHTML=D.q.map(q=>`<li><b>${esc(q[0])}:</b> ${esc(q[1])}</li>`).join('');
$('lr').innerHTML=D.rub.map((r,i)=>`<tr><td><b>${esc(r[0])}</b></td><td class="n">${pct(W[i],0)}</td><td>${esc(r[1])}</td></tr>`).join('');
// 5 funnel
const tot=k=>D.fw.reduce((a,w)=>a+w[k],0),dl=tot(3),cn=tot(4),cv=tot(5),bk=tot(6),hd=tot(7),sq=tot(8);
const late=D.fw.slice(6),att=late.reduce((a,w)=>a+w[6]/D.ft.booked,0)/late.length;
kp('fk',[[num(dl),'dials'],[pct(cn/dl),'connect rate'],[bk,'meetings booked'],[pct(hd/bk,0),'show rate'],[sq,'SQLs accepted'],[pct(att,0),'of meeting target, weeks 7-12']]);
const st=[['Dials',dl],['Connects',cn],['Conversations',cv],['Meetings booked',bk],['Meetings held',hd],['SQLs accepted',sq]];
$('ff').innerHTML=st.map((s,i)=>`<div style="display:grid;grid-template-columns:150px 1fr 120px;gap:10px;align-items:center;padding:6px 0;border-bottom:1px solid var(--rule)"><span>${s[0]}</span><div class="bar" style="height:22px"><i style="width:${Math.max(1.2,Math.sqrt(s[1]/dl)*100)}%"></i></div><span class="n" style="text-align:right"><b>${num(s[1])}</b> ${i?'<span class="small">'+pct(s[1]/st[i-1][1],0)+' of prev.</span>':''}</span></div>`).join('')+'<p class="small">Bar length uses a square-root scale so the later stages stay visible.</p>';
const mx=Math.max(...D.fw.map(w=>w[6]),D.ft.booked);
$('fw').innerHTML='<div style="display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:6px;align-items:end;height:180px;border-bottom:1px solid var(--rule);position:relative">'+`<div style="position:absolute;left:0;right:0;bottom:${D.ft.booked/mx*100}%;border-top:2px dashed var(--red)"></div>`+D.fw.map(w=>`<div style="height:${w[6]/mx*100}%;background:var(--sl);position:relative"><span class="small" style="position:absolute;top:-20px;left:0;right:0;text-align:center">${w[6]}</span></div>`).join('')+'</div><div style="display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:6px" class="small">'+D.fw.map(w=>`<span style="text-align:center">W${w[0]}</span>`).join('')+`</div><p class="small">Dashed red line: target of ${D.ft.booked} meetings a week.</p>`;
$('ft').innerHTML=D.fw.map(w=>`<tr><td>Week ${w[0]}</td>${w.slice(1).map(v=>`<td class="n">${v}</td>`).join('')}</tr>`).join('');
// 6 competitors
$('ch').innerHTML='<tr><th>Area</th>'+D.vend.map(v=>`<th>${esc(v)}</th>`).join('')+'</tr>';
$('cb').innerHTML=D.comp.map(r=>`<tr><td><b>${esc(r[0])}</b></td>${r[1].map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('');
const cw=[.3,.2,.2,.2,.1],crit=Object.keys(D.scores),wt=D.vend.map((v,j)=>crit.reduce((a,c,i)=>a+cw[i]*D.scores[c][j],0));
$('cf').innerHTML=D.vend.map((v,j)=>`<div style="display:grid;grid-template-columns:110px 1fr 50px;gap:10px;align-items:center;padding:5px 0"><span>${esc(v)}</span><div class="bar" style="height:18px"><i style="width:${wt[j]/5*100}%;${j?'':'background:var(--red)'}"></i></div><b class="n" style="text-align:right">${wt[j].toFixed(1)}</b></div>`).join('')+'<p class="small">Weights: India COD/RTO tools 30%, multi-carrier depth 20%, enterprise readiness 20%, fit for brands with own carrier contracts 20%, fit for very small sellers 10%.</p>';
$('cbc').innerHTML=D.bc.map(b=>`<tr><td><b>${esc(b[0])}</b></td><td>${esc(b[1])}</td><td>${esc(b[2])}</td></tr>`).join('');
$('csrc').innerHTML=D.src.map(s=>`<li>${esc(s)}</li>`).join('');
// routing
const ids=['prospects','outreach','calculator','lead-scoring','funnel','competitors'];
const route=()=>{const h=location.hash.slice(1),cur=ids.includes(h)?h:'prospects';ids.forEach(i=>{$('s-'+i).hidden=i!==cur});document.querySelectorAll('#nav a').forEach(a=>a.getAttribute('href')==='#'+cur?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'))};
addEventListener('hashchange',route);route();
}</script>
</body></html>"""

open(sys.argv[1] if len(sys.argv) > 1 else "site.html", "w").write(HTML.replace("__DATA__", json.dumps(D, ensure_ascii=False)))
print("ok")
