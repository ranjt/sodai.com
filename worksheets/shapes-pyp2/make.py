"""2D and 3D shapes worksheet, PYP 2, black and white, 2 pages. python3 make.py"""
import os
H=os.path.dirname(os.path.abspath(__file__))
S='stroke="#000" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"'
D='<defs><pattern id="dot" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r="1" fill="#000"/></pattern><pattern id="str" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v5" stroke="#000" stroke-width="1.2"/></pattern><pattern id="chk" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 0h4v4H0zM4 4h4v4H4z" fill="#000" opacity=".75"/></pattern></defs>'
def svg(body): return f'<svg viewBox="0 0 100 100" width="100%" height="100%" fill="#fff" {S}>{body}</svg>'
import math
def poly(n,r=40,cx=50,cy=52,rot=-90):
    return ' '.join(f'{cx+r*math.cos(math.radians(rot+360*i/n)):.1f},{cy+r*math.sin(math.radians(rot+360*i/n)):.1f}' for i in range(n))
star=' '.join(f'{50+(40 if i%2==0 else 17)*math.cos(math.radians(-90+36*i)):.1f},{54+(40 if i%2==0 else 17)*math.sin(math.radians(-90+36*i)):.1f}' for i in range(10))
SH2={
'circle':(svg('<circle cx="50" cy="50" r="38" fill="url(#dot)"/>'),0,0),
'triangle':(svg('<path d="M50 12L90 84H10z" fill="url(#str)"/>'),3,3),
'square':(svg('<rect x="14" y="14" width="72" height="72" fill="#ddd"/>'),4,4),
'rectangle':(svg('<rect x="6" y="28" width="88" height="46" fill="url(#chk)"/>'),4,4),
'diamond':(svg('<path d="M50 6L82 50 50 94 18 50z" fill="url(#dot)"/>'),4,4),
'oval':(svg('<ellipse cx="50" cy="50" rx="44" ry="28" fill="url(#str)"/>'),0,0),
'pentagon':(svg(f'<polygon points="{poly(5)}" fill="#ddd"/>'),5,5),
'hexagon':(svg(f'<polygon points="{poly(6,40,50,50,0)}" fill="url(#chk)"/>'),6,6),
'heart':(svg('<path d="M50 88C14 62 8 38 22 24c10-9 24-4 28 8 4-12 18-17 28-8 14 14 8 38-28 64z" fill="#000"/>'),2,1),
'star':(svg(f'<polygon points="{star}" fill="url(#dot)"/>'),10,10),
'crescent':(svg('<path d="M62 8C30 10 14 34 22 62c8 24 34 34 56 22C50 80 40 54 52 34c4-8 10-14 10-26z" fill="#ddd"/>'),2,2),
'semi-circle':(svg('<path d="M8 72A42 42 0 0 1 92 72z" fill="url(#str)"/>'),2,2),
}
SH3={
'sphere':(svg('<circle cx="50" cy="50" r="40" fill="url(#dot)"/><path d="M12 54Q50 74 88 54" fill="none" stroke-dasharray="3 3" stroke-width="1.6"/><ellipse cx="34" cy="32" rx="8" ry="5" fill="#fff" stroke="none" transform="rotate(-35 34 32)"/>'),1,0,0),
'pyramid':(svg('<path d="M50 8L92 74 50 92 8 74z" fill="#fff"/><path d="M50 8L50 92M50 8L92 74 50 92z" fill="url(#str)"/><path d="M50 8L8 74 50 92"/>'),5,8,5),
'cube':(svg('<path d="M50 8L88 28V72L50 92 12 72V28z"/><path d="M12 28L50 48 88 28M50 48V92" /><path d="M12 28L50 8 88 28 50 48z" fill="#fff"/><path d="M50 48L88 28V72L50 92z" fill="url(#dot)"/><path d="M12 28L50 48V92L12 72z" fill="#ddd"/>'),6,12,8),
'cone':(svg('<path d="M50 8L84 80A34 12 0 0 1 16 80z" fill="#ddd"/><path d="M50 8L66 80" fill="none" stroke-width="1.6"/><ellipse cx="50" cy="80" rx="34" ry="12" fill="url(#dot)"/>'),2,1,1),
'cylinder':(svg('<path d="M18 22V78A32 12 0 0 0 82 78V22" fill="#ddd"/><ellipse cx="50" cy="22" rx="32" ry="12" fill="#fff"/><path d="M50 90V34" fill="none" stroke-width="1.4" stroke-dasharray="2 3"/>'),3,2,0),
'prism':(svg('<path d="M30 34L72 20 94 60 52 74z" fill="url(#str)"/><path d="M52 74L94 60V66L52 80z" fill="#ddd"/><path d="M6 80L30 34 52 74 52 80z" fill="#fff"/><path d="M6 80L52 80M30 34L72 20" fill="none"/>'),5,9,6),
}
def blank(v): return f'<b class="a">{v}</b>' if v is not None else '<i></i>'
rows3=''.join(f'<div class="r"><div class="sh">{s[0]}</div><div class="tx"><h3>{n}</h3><p>I have {blank(1) if n=="sphere" else "<i></i>"} {"face" if n=="sphere" else "faces"}, {blank(0) if n=="sphere" else "<i></i>"} edges, and {blank(0) if n=="sphere" else "<i></i>"} vertices.</p></div></div>' for n,s in SH3.items())
rows2=''.join(f'<div class="r s"><div class="sh">{s[0]}</div><div class="tx"><h3>{n}</h3><p>I have {blank(0) if n=="circle" else "<i></i>"} sides and {blank(0) if n=="circle" else "<i></i>"} corners.</p></div></div>' for n,s in SH2.items())
def pg(title,rows): return f'''<section class="pg"><header><img src="school-logo.png"><div class="ti"><div class="sc">Pledge Harbor<small>INTERNATIONAL SCHOOL</small></div><h1>{title}</h1><div class="nd"><span>Name: <i></i></span><span>Date: <i></i></span></div></div><div class="pyp">Primary Years<br>Programme</div></header>{rows}</section>'''
CSS='''@font-face{font-family:Fredoka;src:url(fonts/fredoka-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Andika;src:url(fonts/andika-latin-400-normal.woff2)}
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:Andika}
.pg{width:210mm;height:296mm;padding:8mm 12mm;page-break-after:always;display:flex;flex-direction:column;overflow:hidden}
header{display:flex;align-items:center;gap:4mm;border-bottom:.5mm solid #000;padding-bottom:3mm}
header img{height:22mm}.ti{flex:1;text-align:center}.sc{display:none}
h1{font:600 8.5mm Fredoka}.nd{display:flex;justify-content:space-around;margin-top:2mm;font-size:4.6mm}.nd i{display:inline-block;width:42mm;border-bottom:.5mm solid #000}
.pyp{border:.6mm solid #000;border-radius:3mm;padding:1.8mm 3mm;font:600 3.4mm/1.15 Fredoka;text-align:center}
.r{flex:1;display:flex;align-items:center;gap:9mm;border-bottom:.35mm solid #888;padding:0 4mm}
.sh{width:30mm;height:30mm;flex:none}.s .sh{width:17mm;height:17mm;margin:0 6.5mm}
.tx h3{font:600 10mm/1 Fredoka;color:#777}.s .tx h3{font-size:7.4mm}
.tx p{font-size:6mm;margin-top:2mm}.s .tx p{font-size:5.6mm;margin-top:.5mm}
.tx i{display:inline-block;width:11mm;border-bottom:.5mm solid #000;height:4.5mm}
.a{display:inline-block;width:11mm;text-align:center;border-bottom:.5mm solid #000;font:600 7mm/1 Fredoka}
.r:last-child{border:0}'''
open(os.path.join(H,'shapes.html'),'w').write(f'<!doctype html><meta charset=utf-8><title>Shapes PYP 2</title><style>{CSS}</style><svg width="0" height="0" style="position:absolute">{D}</svg>{pg("3D Shapes for PYP 2",rows3)}{pg("2D Shapes for PYP 2",rows2)}')
