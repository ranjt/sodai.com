"""ICT handwriting worksheet (A4 portrait, 2 pages). python3 make.py -> ict-handwriting.html, then render_pdf.js"""
import os, re, sys
H=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,'..','pyp-redesign','make.py')).read()
ns={}; exec(src[src.index('P = {'):src.index('def ic(')],ns); P=ns['P']
P.update({
'tablet':'<rect x="10" y="5" width="28" height="38" rx="3"/><circle cx="24" cy="38" r="1.6"/>',
'phone':'<rect x="14" y="4" width="20" height="40" rx="4"/><path d="M21 38h6"/>',
'keyboard':'<rect x="3" y="12" width="42" height="24" rx="3"/><path d="M9 19h1M15 19h1M21 19h1M27 19h1M33 19h1M39 19h1M9 25h1M15 25h1M21 25h1M27 25h1M33 25h1M39 25h1M14 31h20"/>',
'ball':'<circle cx="24" cy="24" r="17"/><path d="M24 7v34M7 24h34M11 11c8 6 8 20 0 26M37 11c-8 6-8 20 0 26"/>',
'apple':'<path d="M24 14C14 8 6 16 9 28c3 10 9 14 15 11 6 3 12-1 15-11 3-12-5-20-15-14zM24 14c0-5 3-8 7-9"/>',
'mouse':'<rect x="13" y="6" width="22" height="36" rx="11"/><path d="M24 6v13M13 19h22"/>',
})
def ic(n,s=44,sw=2.5): return f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{P[n]}</svg>'
W=170  # content width mm

def row(text,size=12.5,mode='dark',h=17,x0=3):
    """3-line writing row: mode dark/light = traced dashed text, blank = empty."""
    top,mid,base=h*0.18,h*0.55,h*0.86
    t=''
    if mode!='blank':
        col={'dark':'#555','light':'#aaa'}[mode]
        t=f'<text x="{x0}" y="{base}" font-family="Andika" font-size="{size}" fill="#fff" stroke="{col}" stroke-width=".4" stroke-dasharray="1 .8">{text}</text>'
    return (f'<svg class="wr" viewBox="0 0 {W} {h}" width="{W}mm" height="{h}mm">'
      f'<path d="M0 {top}H{W}" stroke="#7aa" stroke-width=".25" stroke-dasharray="1.6 1.2"/>'
      f'<path d="M0 {mid}H{W}" stroke="#e57a7a" stroke-width=".25" stroke-dasharray=".6 .9"/>'
      f'<path d="M0 {base}H{W}" stroke="#444" stroke-width=".35"/>'
      f'<circle cx="1.6" cy="{base}" r="1.1" fill="#3cae5c"/>{t}</svg>')

def smiley(k):
    mouths=['M12 31q8 8 16 0','M12 32h16','M12 34q8-8 16 0']
    return f'<svg viewBox="0 0 40 40" width="13mm" height="13mm" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round"><circle cx="20" cy="20" r="17" fill="#fff6c8"/><circle cx="14" cy="16" r="1.6" fill="#333"/><circle cx="26" cy="16" r="1.6" fill="#333"/><path d="{mouths[k]}" transform="translate(0,-4)"/></svg>'

WORDS=[('Information','info','#e8f5e0'),('Communication','speech','#e3f1fb'),('Technology','laptop','#fff1d6')]
P['info']='<circle cx="24" cy="24" r="18"/><path d="M24 22v13"/><circle cx="24" cy="15" r="1.4" fill="currentColor"/>'
P['speech']='<path d="M6 10h36v22H20l-9 8v-8H6z"/><path d="M13 18h22M13 25h14"/>'
def word_block(w,icon,bg):
    return (f'<div class="wb" style="--bg:{bg}"><div class="wi">{ic(icon,46)}<b>{w}</b></div>'
            f'{row(w,11.5,"dark")}{row(w,11.5,"light")}</div>')
logo='<img src="school-logo.png" class="logo">'
def header(): return f'''<header>{logo}<div class="fields"><div>Grade:</div><div>Subject:</div><div>Name:</div><div>Date:</div></div>
<div class="pyp"><b>Primary Years<br>Programme</b></div></header>'''
techs=[('laptop','Laptop',1),('pencil','Pencil',0),('tablet','Tablet',1),('ball','Ball',0),('phone','Phone',1),('apple','Apple',0),('keyboard','Keyboard',1),('book','Book',0)]
cards=''.join(f'<div class="cd">{ic(i,44,2.2)}<span>{n}</span></div>' for i,n,_ in techs)
page1=f'''<section class="pg">{header()}
<h1><span>Information and Communication Technology</span></h1>
<div class="sec"><div class="tag">1</div><h2>Trace the words. Start at the green dot.</h2></div>
{''.join(word_block(*w) for w in WORDS)}
<div class="sec"><div class="tag">2</div><h2>Now write the words by yourself.</h2></div>
{''.join(f'<div class="wl"><b>{w[0]}</b>{row("",11.5,"blank",14)}</div>' for w in WORDS)}
</section>'''
def blanks(w): return w
page2=f'''<section class="pg">{header()}
<h1><span>Let's Practise ICT</span></h1>
<div class="sec"><div class="tag">3</div><h2>Trace and write the title.</h2></div>
{row("Information and",10.5,"dark",15)}{row("Communication Technology",10.5,"light",15)}{row("",10.5,"blank",15)}
<div class="sec"><div class="tag">4</div><h2>Circle the technology. <small>Tick the ones that need power or a screen.</small></h2></div>
<div class="grid">{cards}</div>
<div class="sec"><div class="tag">5</div><h2>Fill in the missing letters.</h2></div>
<div class="fills">
 <div><b>I n f <i>_</i> r m <i>_</i> t i <i>_</i> n</b><span>Information</span></div>
 <div><b>C <i>_</i> m m u n <i>_</i> c <i>_</i> t i <i>_</i> n</b><span>Communication</span></div>
 <div><b>T <i>_</i> c h n <i>_</i> l <i>_</i> g y</b><span>Technology</span></div>
</div>
<div class="sec"><div class="tag">6</div><h2>Count the letters in each word.</h2></div>
<div class="cnt">{''.join(f'<div>{w}<i></i></div>' for w in ['Information','Communication','Technology'])}</div>
<div class="fb"><b>Q. Was it helpful to improve your handwriting?</b><div class="sm">{smiley(0)}{smiley(1)}{smiley(2)}</div></div>
</section>'''
CSS='''
@font-face{font-family:Fredoka;src:url(fonts/fredoka-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Andika;src:url(fonts/andika-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Andika;src:url(fonts/andika-latin-700-normal.woff2);font-weight:700}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}
body{font-family:Andika;color:#222}
.pg{width:210mm;height:296mm;padding:9mm 20mm 8mm;page-break-after:always;overflow:hidden;position:relative;display:flex;flex-direction:column;gap:2.4mm}
.pg:before{content:"";position:absolute;inset:4mm;border:.7mm dashed #3cae5c;border-radius:6mm;pointer-events:none}
header{display:flex;align-items:center;gap:4mm;margin-bottom:1mm}
.logo{height:22mm;width:auto}
.fields{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.fields div{background:#dff0d8;border-radius:2.5mm;padding:2.2mm 3mm;font-size:3.8mm;height:9mm}
.pyp{width:26mm;text-align:center;background:linear-gradient(90deg,#1b77c2,#f2b705);border-radius:3mm;color:#fff;padding:1.5mm;font-size:3mm;line-height:1.1}
.pyp small{font:600 5mm Fredoka;display:block}
h1{font:600 7.2mm Fredoka;text-align:center;margin:1mm 0}
h1 span{background:#ffe27a;border-radius:99px;padding:.8mm 6mm;display:inline-block;box-shadow:0 .9mm 0 #e7b800}
.sec{display:flex;align-items:center;gap:2.5mm;margin-top:1.5mm}
.tag{width:8mm;height:8mm;border-radius:50%;background:#3cae5c;color:#fff;font:600 5mm/8mm Fredoka;text-align:center;flex:none}
h2{font:600 4.8mm Fredoka}h2 small{font:400 3.3mm Andika;color:#666;display:block}
.wb{background:var(--bg);border-radius:4mm;padding:1.5mm 0 1mm}.wb svg.wr{background:transparent;margin:0 auto;display:block}
.wi{display:flex;align-items:center;gap:3mm;padding:0 4mm;color:#333}
.wi b{font:600 5.2mm Fredoka}
svg.wr{display:block;overflow:visible}
.wl{display:flex;flex-direction:column}.wl b{display:none}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.cd{border:.6mm solid #333;border-radius:4mm;height:26mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm;font:600 3.8mm Fredoka;background:#fafafa}
.fills{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.fills div{border:.5mm dashed #3cae5c;border-radius:3mm;text-align:center;padding:2.5mm}
.fills b{font:600 4.3mm Fredoka;white-space:nowrap;display:block}.fills i{font-style:normal;display:inline-block;width:4mm;border-bottom:.5mm solid #000;color:transparent}
.fills span{font-size:3mm;color:#888}
.cnt{display:flex;gap:3mm}.cnt div{flex:1;font:600 4.6mm Fredoka;display:flex;align-items:center;gap:2mm}.cnt i{width:12mm;height:10mm;border:.6mm solid #333;border-radius:2mm}
.fb{margin-top:auto;display:flex;align-items:center;justify-content:space-between;font-size:4.6mm;border-top:.5mm dotted #999;padding-top:2mm}.sm{display:flex;gap:3mm}
'''
BW=[('#dff0d8','#fff'),('#3cae5c','#000'),('#e57a7a','#999'),('#7aa','#777'),('#ffe27a','#fff'),('#e7b800','#000'),('#e8f5e0','#fff'),('#e3f1fb','#fff'),('#fff1d6','#fff'),('#fff6c8','#fff'),('#fafafa','#fff'),
 ('linear-gradient(90deg,#1b77c2,#f2b705)','#000'),('#555','#000'),('#aaa','#888')]
out=f'<!doctype html><meta charset=utf-8><title>ICT handwriting worksheet</title><style>{CSS}</style>{page1}{page2}'
if os.environ.get('BW'):
    for a,b in BW: out=out.replace(a,b)
    out=out.replace('green dot','black dot')
    out=out.replace('.fields div{','.fields div{border:.5mm solid #000;').replace('.wb{','.wb{border:.5mm solid #000;')
    out=out.replace('.pg:before{','.pg:before{border-style:solid !important;')
open(os.path.join(H,'ict-handwriting-bw.html' if os.environ.get('BW') else 'ict-handwriting.html'),'w').write(out)
