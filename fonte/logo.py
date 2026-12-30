# Gera o wordmark (img/logo.svg e img/logo-claro.svg) com a Epilogue Black, em curvas.
# uso: python3 fonte/logo.py EpilogueBlack.otf   (precisa de fonttools e uharfbuzz)
import sys,os,io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img')
def dados(f):b=io.BytesIO();f.save(b);return b.getvalue()
def linha(f,txt,alt,x,esp=0):
    d=dados(f);ft=hb.Font(hb.Face(d));b=hb.Buffer();b.add_str(txt);b.guess_segment_properties();hb.shape(ft,b,{'kern':True,'liga':False})
    gs=f.getGlyphSet();o=f.getGlyphOrder();e=alt/f['head'].unitsPerEm;p='';cx=[1e9,1e9,-1e9,-1e9]
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        g=gs[o[i.codepoint]];m=(e,0,0,-e,x+q.x_offset*e,0);s=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));g.draw(TransformPen(s,m));p+=s.getCommands()
        bp=BoundsPen(gs);g.draw(TransformPen(bp,m))
        if bp.bounds:cx=[min(cx[0],bp.bounds[0]),min(cx[1],bp.bounds[1]),max(cx[2],bp.bounds[2]),max(cx[3],bp.bounds[3])]
        x+=q.x_advance*e+esp
    return p,cx
E=TTFont(sys.argv[1])
p,(x0,y0,x1,y1)=linha(E,'Isabelly Pugione',100,0,-1.2)
w,h=x1-x0,y1-y0
for n,cor in(('logo','#6B3A22'),('logo-claro','#FFF7EA')):
    open(os.path.join(R,n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Isabelly Pugione"><path fill="{cor}" d="{p}"/></svg>')
    print(n,round(w),round(h))
