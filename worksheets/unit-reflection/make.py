"""Unit reflection (Music), A4 black and white. python3 make.py -> unit-reflection.html"""
import os
H=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,'..','pyp-redesign','make.py')).read()
ns={}; exec(src[src.index('P = {'):src.index('def ic(')],ns); P=ns['P']
P['music']='<path d="M18 36V10l20-5v26"/><circle cx="12" cy="36" r="6"/><circle cx="32" cy="32" r="6"/>'
def ic(n,s=40,sw=2.4): return f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="#000" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'
def face(k):
    mouth=['M12 33q8-7 16 0','M12 32q8-4 16 0','M12 31h16','M12 29q8 6 16 0','M11 27q9 11 18 0']
    brow=['M10 12l7 3M30 12l-7 3','','','','']
    extra='<path d="M33 19q2 4 0 6" />' if k==0 else ''
    eyes='<circle cx="14" cy="18" r="1.8" fill="#000"/><circle cx="26" cy="18" r="1.8" fill="#000"/>' if k<4 else '<path d="M11 19q3-4 6 0M23 19q3-4 6 0"/>'
    fill='#fff'
    return f'<svg viewBox="0 0 40 40" width="15mm" height="15mm" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"><circle cx="20" cy="20" r="18" fill="{fill}"/>{eyes}<path d="{brow[k]}"/>{extra}<path d="{mouth[k]}" transform="translate(0,-1)"/></svg>'
labels=['Terrible','Bad','Good','Great','Awesome']
faces=''.join(f'<div class="fc">{face(i)}<span>{l}</span><i></i></div>' for i,l in enumerate(labels))
def lines(n): return ''.join('<div class="ln"></div>' for _ in range(n))
def lab(icon,t): return f'<div class="lab">{ic(icon,30)}<b>{t}</b></div>'
html=f'''<!doctype html><meta charset=utf-8><title>Unit reflection</title><style>
@font-face{{font-family:Fredoka;src:url(fonts/fredoka-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Andika;src:url(fonts/andika-latin-400-normal.woff2);font-weight:400}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{font-family:Andika;color:#000}}
.pg{{width:210mm;height:296mm;padding:9mm 15mm 8mm;position:relative;display:flex;flex-direction:column;gap:4mm;overflow:hidden}}
.pg:before{{content:"";position:absolute;inset:4mm;border:.8mm solid #000;border-radius:6mm;pointer-events:none}}
.pg:after{{content:"";position:absolute;inset:6.2mm;border:.4mm dashed #000;border-radius:4.5mm;pointer-events:none}}
header{{display:flex;align-items:center;gap:4mm;padding-top:1mm}}
header img{{height:20mm}}.sch{{font:600 5.4mm/1.15 Fredoka;flex:1}}.sch small{{display:block;font:400 3.2mm Andika;letter-spacing:.4mm}}
.pyp{{border:.6mm solid #000;border-radius:3mm;padding:1.5mm 3mm;font:600 3.2mm/1.15 Fredoka;text-align:center}}
h1{{text-align:center;font:600 10mm/1 Fredoka;margin-top:1mm;display:flex;justify-content:center;align-items:center;gap:4mm}}
h1 span{{border:.8mm solid #000;border-radius:99px;padding:1.2mm 8mm;background:#000;color:#fff;box-shadow:0 1mm 0 #fff,0 1.6mm 0 #000}}
.sub{{text-align:center;font:600 6mm Fredoka;display:flex;justify-content:center;align-items:center;gap:3mm;margin-top:-1mm}}
.fld{{display:flex;align-items:flex-end;gap:3mm;font:600 4.8mm Fredoka}}.fld i{{flex:1;border-bottom:.6mm solid #000;height:7mm}}
.fld svg{{margin-bottom:1mm}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:5mm}}
.box{{border:.8mm solid #000;border-radius:5mm;padding:3mm 4mm;height:42mm;position:relative;margin-top:3mm;
 background-image:radial-gradient(#000 .35px,transparent .6px);background-size:4mm 4mm}}
.box .lab{{position:absolute;top:-4.6mm;left:4mm;background:#fff;padding:0 3mm}}
.lab{{display:flex;align-items:center;gap:2.4mm;font:600 5mm Fredoka}}
.box .t{{background:#fff;margin:5mm auto 0;width:max-content}}
.sec{{display:flex;flex-direction:column;gap:1mm}}
.ln{{border-bottom:.45mm solid #000;height:8.5mm}}
.want{{border:.8mm dashed #000;border-radius:5mm;padding:3mm 5mm 1mm}}
.rate{{display:flex;justify-content:space-between;align-items:flex-start;position:relative;padding:2mm 6mm 0;margin-top:1mm}}

.fc{{display:flex;flex-direction:column;align-items:center;gap:1.5mm;font:600 3.8mm Fredoka;width:22mm;position:relative}}
.fc i{{width:5mm;height:5mm;border:.6mm solid #000;border-radius:50%;background:#fff;margin-top:1mm;position:relative;z-index:1}}
.fc span{{order:3;margin-top:2mm}}.fc i{{order:2;margin-top:6mm}}
.fc svg{{order:1}}
.rate+.lab{{margin-top:2mm}}
.star{{position:absolute;right:11mm;bottom:12mm}}
</style><section class="pg">
<header><img src="school-logo.png"><div class="sch">Pledge Harbor<small>INTERNATIONAL SCHOOL</small></div><div class="pyp">Primary Years<br>Programme</div></header>
<h1>{ic("star",34,2.2)}<span>Unit Reflection</span>{ic("star",34,2.2)}</h1>
<div class="sub">{ic("music",34)}Music{ic("music",34)}</div>
<div class="fld">{ic("pencil",26)}<span>Name and Grade</span><i></i></div>
<div class="fld">{ic("book",26)}<span>Unit Name</span><i></i></div>
<div class="two">
 <div class="box">{lab("bulb","All the things I learned")}</div>
 <div class="box">{lab("star","I enjoyed most!")}</div>
</div>
<div class="sec">{lab("music","Skills I developed in Music")}{lines(2)}</div>
<div class="want">{lab("sprout","Something I want to learn in next unit")}{lines(2)}</div>
{lab("heart","Rating of this unit learning")}
<div class="rate">{faces}</div>
<div class="sec">{lab("pencil","The main reason for my rating:")}{lines(2)}</div>
</section>'''
open(os.path.join(H,'unit-reflection.html'),'w').write(html)
