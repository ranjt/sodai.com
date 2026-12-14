"""Redesigned IB PYP Unit 1 pack, black and white. Run: python3 make.py  -> Unit_1_PYP_BW.html (then render_pdf.js)"""
import html, os
H = os.path.dirname(os.path.abspath(__file__))

P = {  # 48x48 line icons
'globe':'<circle cx="24" cy="24" r="17"/><ellipse cx="24" cy="24" rx="7" ry="17"/><path d="M7 24h34M10 15q14 5 28 0M10 33q14-5 28 0"/>',
'map':'<path d="M6 12l12-4 12 4 12-4v28l-12 4-12-4-12 4zM18 8v28M30 12v28"/>',
'mountain':'<path d="M4 40l14-26 8 13 5-7 13 20zM14 21l4-7 4 7"/><circle cx="38" cy="10" r="4"/>',
'compass':'<circle cx="24" cy="24" r="18"/><path d="M31 17l-4 10-10 4 4-10z"/><circle cx="24" cy="24" r="1.5"/><path d="M24 3v4M24 41v4M3 24h4M41 24h4"/>',
'pin':'<path d="M24 43S10 29 10 19a14 14 0 0 1 28 0c0 10-14 24-14 24z"/><circle cx="24" cy="19" r="5"/>',
'scales':'<path d="M24 8v31M14 41h20M9 14h30M9 14L4 27h10zM39 14l-5 13h10z"/><path d="M4 27q5 7 10 0M34 27q5 7 10 0"/><circle cx="24" cy="8" r="2"/>',
'heart':'<path d="M24 41C9 31 5 22 9 15c4-6 13-4 15 3 2-7 11-9 15-3 4 7 0 16-15 26z"/>',
'palette':'<path d="M24 6C13 6 6 14 6 23c0 10 8 19 18 19 5 0 6-3 4-6s-1-6 4-6h4c5 0 6-3 6-7 0-10-8-17-18-17z"/><circle cx="16" cy="22" r="2.4"/><circle cx="23" cy="14" r="2.4"/><circle cx="32" cy="17" r="2.4"/>',
'cube':'<path d="M24 5l17 9v19L24 43 7 33V14zM7 14l17 9 17-9M24 23v20"/>',
'gear':'<circle cx="24" cy="24" r="14" stroke-width="6" stroke-dasharray="5.4 5.4"/><circle cx="24" cy="24" r="11"/><circle cx="24" cy="24" r="4.5"/>',
'link':'<rect x="4" y="16" width="25" height="16" rx="8"/><rect x="19" y="16" width="25" height="16" rx="8"/>',
'cause':'<rect x="3" y="15" width="12" height="18" rx="2"/><path d="M19 24h14M28 18l7 6-7 6"/><rect x="36" y="15" width="9" height="18" rx="2" transform="rotate(14 40 33)"/>',
'eye':'<path d="M3 24C9 12 39 12 45 24 39 36 9 36 3 24z"/><circle cx="24" cy="24" r="7"/><circle cx="24" cy="24" r="2" fill="#000"/>',
'shield':'<path d="M24 5l16 6v13c0 10-8 16-16 19C16 40 8 34 8 24V11z"/><path d="M16 24l6 6 11-12"/>',
'clock':'<circle cx="24" cy="24" r="18"/><path d="M24 12v12l8 5"/>',
'bulb':'<path d="M24 5c-9 0-13 7-10 14 2 4 4 6 4 11h12c0-5 2-7 4-11 3-7-1-14-10-14zM19 35h10M21 40h6"/>',
'people':'<circle cx="16" cy="15" r="5"/><path d="M6 38c0-11 20-11 20 0"/><circle cx="33" cy="18" r="4.5"/><path d="M28 37c0-9 14-9 14 0"/>',
'star':'<path d="M24 5l5.5 13 14.500 1-11 9.500 3.500 13.500L24 34.500 11.500 42 15 28.500 4 19l14.500-1z"/>',
'book':'<path d="M24 13C18 9 10 9 5 11v26c5-2 13-2 19 2 6-4 14-4 19-2V11c-5-2-13-2-19 2zM24 13v26"/>',
'lion':'<circle cx="24" cy="25" r="10"/><path d="M24 4l3 6 6-4 1 7 7 0-3 6 6 3-5 4 4 5-7 1 0 7-6-3-6 3-1-7-7-1 4-5-5-4 6-3-3-6h7l1-7 6 4z" stroke-width="2"/><circle cx="20" cy="23" r="1.3" fill="#000"/><circle cx="28" cy="23" r="1.3" fill="#000"/><path d="M21 29q3 3 6 0"/>',
'math':'<path d="M10 14h12M16 8v12M28 14h12M11 32l10 8M21 32l-10 8M28 34h12M28 40h12"/>',
'aa':'<path d="M5 38L15 10l10 28M9 28h12M31 38V10M31 10c7 0 11 2 11 6s-4 5-11 5c8 0 12 2 12 7s-5 10-12 10z" /><text x="0" y="0" fill="none"></text>',
'uoi':'<circle cx="20" cy="20" r="14"/><ellipse cx="20" cy="20" rx="5.500" ry="14"/><path d="M6 20h28M31 31l13 13" stroke-width="4"/>',
'run':'<circle cx="29" cy="8" r="4"/><path d="M27 14l-7 12 9 6-2 11M27 17l11 6M25 18l-11 3M20 26l-9 10"/>',
'laptop':'<rect x="9" y="9" width="30" height="22" rx="2"/><path d="M3 37h42l-4 4H7zM20 31v3M28 31v3M18 20l4 4-4 4M26 28h6"/>',
'music':'<path d="M18 36V10l20-5v26"/><circle cx="12" cy="36" r="6" fill="#000"/><circle cx="32" cy="32" r="6" fill="#000"/>',
'bn':'<text x="24" y="38" font-family="FreeSerif,serif" font-size="40" text-anchor="middle" fill="#000" stroke="none">ক</text>',
'pencil':'<path d="M8 40l2-9L32 9l7 7L17 38zM28 13l7 7M8 40l9-2"/>',
'speech':'<path d="M6 10h36v22H20l-9 8v-8H6z"/><path d="M13 18h22M13 25h14"/>',
'sprout':'<path d="M24 42V22M24 28C24 18 14 14 8 15c0 9 6 14 16 13zM24 24c0-8 8-13 16-12 0 9-7 14-16 12z"/>',
}
def ic(n, s=44, sw=2.6, cls=''):
    return f'<svg class="ic {cls}" width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="#000" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'

UNITS = [
 dict(n=1, theme='Where we are in place and time', ticon='pin', ct='Locations show our own special place in the world.',
  lines=[('Shape and structure of maps and globes','map'),('Landforms and their characteristics','mountain'),('Uses of geographical tools in our everyday life','compass')],
  spec=[('Form','cube'),('Function','gear'),('Connection','link')],
  add=['Maps','Landforms','Location','Geography'],
  atl=['Self-management skills','Thinking skills'], atli=['clock','bulb'], lp=[('Courageous','lion'),('Knowledgeable','book')]),
 dict(n=2, theme='Sharing the planet', ticon='globe', ct='Everyone has a right to what they need, and communities share that responsibility.',
  lines=[('Why some communities have more of what they need than others','globe'),('How people see fairness differently','scales'),('The rights and responsibilities people share','heart')],
  spec=[('Causation','cause'),('Perspective','eye'),('Responsibility','shield')],
  add=['Cycles','Environment','Climate','Fairness','Equality and equity','Place','Citizenship','Reciprocity','Values'],
  atl=['Social skills','Thinking skills'], atli=['people','bulb'], lp=[('Caring','heart'),('Principled','scales')]),
 dict(n=3, theme='How we express ourselves', ticon='palette', ct='Nature inspires people to create, and others find their own meaning in it.',
  lines=[('How people notice and respond to the natural world','sprout'),('The forms people use to express what they notice','palette'),('How others find their own meaning in what someone made','speech')],
  spec=[('Perspective','eye'),('Form','cube'),('Connection','link')],
  add=['Biodiversity','Place','Perception','Expression','Habitat','Media','Interpretation','Audience','Response'],
  atl=['Thinking skills','Communication skills'], atli=['bulb','speech'], lp=[('Open-minded','globe'),('Communicators','speech')]),
]

def unit_page(u):
    lines=''.join(f'<div class="loi"><b class="num">{i+1}</b>{ic(i_,56,2.3)}<p>{html.escape(t)}</p></div>' for i,(t,i_) in enumerate(u['lines']))
    spec=''.join(f'<div class="concept">{ic(i_,66,2.3)}<span>{t}</span></div>' for t,i_ in u['spec'])
    add=''.join(f'<span class="tag">{html.escape(t)}</span>' for t in u['add'])
    atl=''.join(f'<div class="row">{ic(i_,42)}<span>{t}</span></div>' for t,i_ in zip(u['atl'],u['atli']))
    lp=''.join(f'<div class="row">{ic(i_,42)}<span>{t}</span></div>' for t,i_ in u['lp'])
    return f'''<section class="page unit">
<div class="frame">
 <div class="head"><div class="badge"><small>UNIT</small><b>{u['n']}</b></div>
  <div class="ttl"><small>PYP Unit of Inquiry · Transdisciplinary theme</small><h1>{html.escape(u['theme'])}</h1></div>
  <div class="tic">{ic(u['ticon'],70,2.2)}</div></div>
 <div class="ct"><div class="lab">{ic('bulb',26,2.6,'w')}Central idea</div><p>{html.escape(u['ct'])}</p></div>
 <div class="lab2">{ic('compass',26)}Lines of inquiry</div>
 <div class="lois">{lines}</div>
 <div class="two">
  <div><div class="lab2">{ic('puzzle' if 'puzzle' in P else 'cube',26)}Specified concepts</div><div class="concepts">{spec}</div></div>
  <div><div class="lab2">{ic('star',26)}Additional concepts</div><div class="tags">{add}</div></div>
 </div>
 <div class="two b">
  <div class="box"><div class="lab3">{ic('pencil',22,2.6,'w')}ATL skills</div>{atl}</div>
  <div class="box"><div class="lab3">{ic('star',22,2.6,'w')}Learner profile</div>{lp}</div>
 </div>
</div></section>'''

NAMES=['Nujhat Tabassum Diya','Kaniz Afifa Anha','Araf Bhuiyan','Munif Munawar Nuhad','Saniyat Alam Zayan','Md Sarfaraz Hossain Ariyan','Sulobdho Chinton']
def names_page():
    cards=''.join(f'<div class="nm"><div class="av">{ic("star",46,2.2)}</div><div><small>Learner {i+1}</small><b>{html.escape(n)}</b></div></div>' for i,n in enumerate(NAMES))
    return f'<section class="page names"><div class="frame"><div class="head c"><div class="tic" style="width:20mm;height:20mm">{ic("people",56,2.2)}</div><div class="ttl"><small>PYP · Our class of inquirers</small><h1>Our Learners</h1></div></div><div class="nms">{cards}</div></div></section>'

SUBJ=[('Math','math',''),('English','aa',''),('UOI','uoi','Unit of Inquiry'),('Bangla','bn',''),('PSPE','run','Personal, Social and Physical Education'),('VA','palette','Visual Arts'),('ICT','laptop','Information and Communication Technology'),('Music','music','')]
def subj_page(name,icon,sub):
    one=f'<div class="lbl"><div class="li">{ic(icon,92,2.4) if icon!="aa" else "<span class=aa>Aa</span>"}</div><div class="lt"><h2>{name}</h2><small>{sub or "&nbsp;"}</small><div class="nl"><span>Name</span><i></i></div></div></div>'
    return f'<section class="page subj">{one*4}</section>'

CSS='''
@font-face{font-family:Fredoka;src:url(fonts/fredoka-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Andika;src:url(fonts/andika-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Andika;src:url(fonts/andika-latin-700-normal.woff2);font-weight:700}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}
body{font-family:Andika,sans-serif;color:#000;background:#fff}
.page{width:210mm;height:296mm;padding:9mm;page-break-after:always;overflow:hidden;position:relative}
.frame{height:100%;border:2.2mm solid #000;border-radius:7mm;padding:7mm 8mm;position:relative;display:flex;flex-direction:column;gap:3mm;justify-content:space-between;
 outline:.6mm solid #000;outline-offset:-4.4mm}
.frame:before{content:"";position:absolute;inset:0;border-radius:5mm;opacity:.07;
 background-image:radial-gradient(#000 1.2px,transparent 1.3px);background-size:4mm 4mm;pointer-events:none}
.head{display:flex;align-items:center;gap:6mm;border-bottom:.8mm solid #000;padding-bottom:4mm}
.head.c{flex-direction:column;text-align:center;border:0}
.badge{width:30mm;height:30mm;border-radius:50%;background:#000;color:#fff;display:grid;place-items:center;flex:none;
 box-shadow:0 0 0 1.4mm #fff,0 0 0 2.2mm #000;text-align:center;padding-top:3mm}
.badge small{font:600 4.2mm Fredoka;letter-spacing:1.2mm;display:block;margin-bottom:-4mm}
.badge b{font:600 19mm/1 Fredoka;display:block;margin-top:-3mm}
.ttl{flex:1}.ttl small{font-size:3.4mm;letter-spacing:.6mm;text-transform:uppercase;font-weight:700}
h1{font:600 12.5mm/1.05 Fredoka;margin-top:1.5mm}
.tic{flex:none;width:26mm;height:26mm;border:.8mm dashed #000;border-radius:50%;display:grid;place-items:center}
.ct{border:.9mm solid #000;border-radius:5mm;padding:9mm 7mm 6mm;position:relative;text-align:center;background:#fff}
.ct .lab{position:absolute;top:-4.4mm;left:50%;transform:translateX(-50%);background:#000;color:#fff;border-radius:99px;padding:1.2mm 6mm 1.2mm 4mm;
 font:600 4.6mm Fredoka;display:flex;gap:2mm;align-items:center;white-space:nowrap;letter-spacing:.3mm}
.ct p{font:600 8.2mm/1.22 Fredoka}
.ic.w{stroke:#fff;filter:none}.ic.w [fill="#000"]{fill:#fff}
.lab2{font:600 5.8mm Fredoka;display:flex;align-items:center;gap:2.4mm;margin-bottom:1.6mm}
.lab2:after{content:"";flex:1;border-top:.7mm dotted #000;margin-left:2mm}
.lois{display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm}
.loi{border:.7mm solid #000;border-radius:4mm;padding:6mm 3mm 4mm;gap:2mm;text-align:center;position:relative;display:flex;flex-direction:column;align-items:center;gap:2mm;background:#fff}
.loi .num{position:absolute;top:-3.4mm;left:3mm;width:7mm;height:7mm;border-radius:50%;background:#000;color:#fff;font:600 4.2mm/7mm Fredoka;text-align:center}
.loi p{font-size:4.3mm;line-height:1.3;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.concepts{display:flex;gap:2.5mm}
.concept{flex:1;border:.7mm solid #000;border-radius:3.5mm;padding:3mm 1mm;gap:1.5mm;display:flex;flex-direction:column;align-items:center;gap:1mm;text-align:center}
.concept span{font:600 4.4mm Fredoka;letter-spacing:.2mm}
.tags{display:flex;flex-wrap:wrap;gap:2mm}
.tag{border:.6mm solid #000;border-radius:99px;padding:.8mm 2.8mm;font-size:3.6mm;font-weight:700;background:#fff}
.tag:nth-child(3n+1){background:#000;color:#fff}
.two.b{margin-top:0}
.box{border:.9mm solid #000;border-radius:5mm;padding:8mm 5mm 4mm;position:relative;display:flex;flex-direction:column;gap:2.5mm;background:#fff}
.lab3{position:absolute;top:-4.6mm;left:5mm;background:#000;color:#fff;border-radius:99px;padding:1.2mm 5mm 1.2mm 3mm;font:600 5.2mm Fredoka;display:flex;gap:1.8mm;align-items:center}
.row{display:flex;align-items:center;gap:3mm;font:600 5.2mm Fredoka;border-bottom:.4mm dotted #000;padding-bottom:1.8mm}
.row:last-child{border:0}
/* names */
.nms{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:5mm;flex:1;min-height:0}
.nm{border:.9mm solid #000;border-radius:5mm;padding:5mm;display:flex;align-items:center;gap:4mm;background:#fff}
.nm:last-child{grid-column:1/-1;justify-self:center;width:calc(50% - 2.5mm)}
.av{width:22mm;height:22mm;flex:none;border-radius:50%;border:.7mm dashed #000;display:grid;place-items:center}
.nm small{display:block;font-size:3.8mm;letter-spacing:.5mm;text-transform:uppercase;font-weight:700}
.nm b{font:600 7.4mm/1.15 Fredoka}
/* subject labels */
.subj{display:flex;flex-direction:column;gap:5mm;padding:9mm}
.lbl{flex:1;border:1.6mm solid #000;border-radius:7mm;outline:.5mm dashed #000;outline-offset:2.2mm;display:flex;align-items:center;gap:8mm;padding:0 9mm;position:relative;margin:2mm}
.li{width:42mm;height:42mm;border-radius:50%;background:#000;display:grid;place-items:center;flex:none}
.li .ic{stroke:#fff}.li .ic [fill="#000"]{fill:#fff}.li .ic text{fill:#fff}
.aa{color:#fff;font:600 21mm/1 Fredoka}
.lt{flex:1}.lt h2{font:600 24mm/1 Fredoka;letter-spacing:.5mm}
.lt small{display:block;font-size:4mm;font-weight:700;letter-spacing:.3mm;margin:1.5mm 0 5mm}
.nl{display:flex;align-items:flex-end;gap:3mm;font:600 4.6mm Fredoka}.nl i{flex:1;border-bottom:.6mm solid #000;height:7mm}
'''
body=''.join(unit_page(u) for u in UNITS)+names_page()+''.join(subj_page(*s) for s in SUBJ)
open(os.path.join(H,'Unit_1_PYP_BW.html'),'w').write(f'<!doctype html><meta charset=utf-8><title>PYP Unit planner pack</title><style>{CSS}</style>{body}')
