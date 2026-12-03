"""Add real photographs (Wikimedia Commons) onto an existing worksheet PDF without touching its text.
Usage: python3 add_photos.py layout.json photos_dir original.pdf output.pdf
layout.json: {"credits": [...], "slots": [{"page":1,"box":[x0,y0,x1,y1],"photo":"file.jpg","focus":[0.5,0.5],"num":1}]}
Boxes are in pixels of a page rendered at 80 dpi, measured from the top left (as in pdftoppm -r 80)."""
import io, json, os, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image

layout, photos, src, out = sys.argv[1:5]
L = json.load(open(layout)); K = 72 / 80
rd = PdfReader(src); wr = PdfWriter()

def cover(im, bw, bh, fx, fy):
    w, h = im.size; s = max(bw / w, bh / h); cw, ch = bw / s, bh / s
    x0 = min(max(fx * w - cw / 2, 0), w - cw); y0 = min(max(fy * h - ch / 2, 0), h - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(bw * 4), int(bh * 4)), Image.LANCZOS)

for pno, page in enumerate(rd.pages, start=1):
    W, H = float(page.mediabox.width), float(page.mediabox.height)
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
    for s in L['slots']:
        if s['page'] != pno: continue
        x0, y0, x1, y1 = [v * K for v in s['box']]; bw, bh = x1 - x0, y1 - y0
        im = cover(Image.open(os.path.join(photos, s['photo'])).convert('RGB'), bw, bh, *s.get('focus', [.5, .5]))
        c.saveState(); p = c.beginPath(); p.roundRect(x0, H - y1, bw, bh, 3); c.clipPath(p, stroke=0, fill=0)
        c.drawImage(ImageReader(im), x0, H - y1, bw, bh); c.restoreState()
        c.setStrokeColorRGB(.35, .35, .35); c.setLineWidth(.6); c.roundRect(x0, H - y1, bw, bh, 3, stroke=1, fill=0)
        if s.get('num'):
            c.setFillColorRGB(.1, .1, .1); c.circle(x0 + 7, H - y0 - 7, 5.2, stroke=0, fill=1)
            c.setFillColorRGB(1, 1, 1); c.setFont('Helvetica-Bold', 7); c.drawCentredString(x0 + 7, H - y0 - 9.4, str(s['num']))
    if pno == len(rd.pages) and L.get('credits'):
        c.setFillColorRGB(.3, .3, .3); c.setFont('Helvetica', 4.6)
        ty = H - 845 * K
        c.drawString(40, ty, 'Photographs: Wikimedia Commons (public domain, CC BY or CC BY-SA). Credits:')
        line, lines = '', []
        for t in L['credits']:
            if c.stringWidth(line + t, 'Helvetica', 4.6) > W - 90: lines.append(line); line = ''
            line += t + '  '
        lines.append(line)
        for i, t in enumerate(lines): c.drawString(40, ty - 6 * (i + 1), t)
    c.save(); buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0]); wr.add_page(page)
wr.add_metadata(rd.metadata or {}); wr.write(out)
print('written', out)
