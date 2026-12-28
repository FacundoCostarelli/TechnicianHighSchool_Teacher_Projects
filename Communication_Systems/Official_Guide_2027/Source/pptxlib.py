"""Writes a structured .pptx by hand: theme, master, layouts, placeholders, native equations and tables, notes, sections, click steps."""
import zipfile, html, re, os
from PIL import Image
from mathx import omml, inline, parse, tall
from dsl import tx
E_ = html.escape; EMU = 914400
NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
RT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'; HD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
C = dict(dk1='14213D', lt1='FFFFFF', dk2='14213D', lt2='EEF3F8', accent1='257DE0', accent2='C2470A', accent3='0A7D66', accent4='7A5AF5', accent5='D6336C', accent6='5C677D', hlink='1D5FAF', folHlink='7A5AF5')
def clr(c): return f'<a:schemeClr val="{c}"/>'
def fill(c): return f'<a:solidFill>{clr(c)}</a:solidFill>' if c else '<a:noFill/>'
def xf(x, y, w, h, t='a'): return f'<{t}:xfrm><a:off x="{round(x*EMU)}" y="{round(y*EMU)}"/><a:ext cx="{round(w*EMU)}" cy="{round(h*EMU)}"/></{t}:xfrm>'
def plain(n):
    if isinstance(n, list): return ''.join(map(plain, n))
    k = n[0]
    if k == 'row': return plain(n[1])
    if k == 'frac': return f'({plain(n[1])})/({plain(n[2])})'
    if k == 'par': return n[1] + plain(n[3]) + n[2]
    if k == 'sqrt': return f'√({plain(n[1])})'
    if k == 'bar': return plain(n[1])
    if k == 'ss': return plain(n[1]) + (('_' + plain(n[2])) if n[2] is not None else '') + (('^' + plain(n[3])) if n[3] is not None else '')
    return n[1]
def aslist(a): return a if isinstance(a, list) else [a]
def width(n):
    """Approximate width in ems."""
    if isinstance(n, list): return sum(map(width, n))
    k = n[0]
    if k == 'row': return width(n[1])
    if k == 'frac': return max(width(n[1]), width(n[2])) + .2
    if k == 'par': return width(n[3]) + .8
    if k == 'sqrt': return width(n[1]) + .8
    if k == 'bar': return width(n[1])
    if k == 'ss': return width(n[1]) + .72 * max(width(n[2]) if n[2] is not None else 0, width(n[3]) if n[3] is not None else 0)
    if k == 'o' and n[1] in '=+-−·<>≤≥⇒→±×≪≫≈': return 1.05
    return .53 * len(n[1])
def tallness(n):
    if isinstance(n, list): return max([1.2] + [tallness(x) for x in n])
    if n[0] == 'frac': return tallness(n[1]) + tallness(n[2])
    if n[0] in ('row', 'sqrt', 'bar'): return tallness(n[1])
    if n[0] == 'par': return tallness(n[3])
    if n[0] == 'ss': return max(tallness(n[1]), 1.45)
    return 1.2
class Slide:
    def __init__(s, deck, layout): s.d, s.lay, s.sh, s.id, s.rel, s.steps, s.notes, s.sec = deck, layout, [], 1, [], [], '', None
    def nid(s): s.id += 1; return s.id
    def runs(s, t, size=None, color=None, bold=None, mcolor='tx1'):
        o = ''; math = False; lg = 'es-AR' if s.d.L == 'es' else 'en-US'; sz = f' sz="{round(size*100)}"' if size else ''; f = fill(color) if color else ''
        for x in inline(t):
            if x[0] == 'm': math = True; o += f'<a14:m xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main"><m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">{omml(x[1], s.d.L, round((size or 20)*100), clr(color or mcolor), True)}</m:oMath></a14:m>'; continue
            b = ' b="1"' if x[0] == 'b' or bold else ''; i = ' i="1"' if x[0] == 'i' else ''
            o += f'<a:r><a:rPr lang="{lg}"{sz}{b}{i} dirty="0">{f}</a:rPr><a:t>{E_(x[1], quote=False)}</a:t></a:r>'
        return o, math
    def wrap(s, make, math):
        """Shapes with equations need a fallback for programs that do not know them."""
        if not math: s.sh.append(make(None)); return
        full = make(None); fb = re.sub(r'<a14:m.*?</a14:m>', lambda m: '<a:r><a:rPr lang="en-US"/><a:t>' + ''.join(re.findall(r'<m:t[^>]*>(.*?)</m:t>', m.group(0))) + '</a:t></a:r>', full)
        s.sh.append(f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">{full}</mc:Choice><mc:Fallback>{fb}</mc:Fallback></mc:AlternateContent>')
    def ph(s, typ, idx, paras, name, box=None, **k):
        i = s.nid(); rs = [s.runs(p, **k) for p in paras]; body = ''.join(f'<a:p>{r[0]}</a:p>' for r in rs)
        s.wrap(lambda _: f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="{typ}"{f" idx={chr(34)}{idx}{chr(34)}" if idx else ""}/></p:nvPr></p:nvSpPr><p:spPr>{xf(*box) if box else ""}</p:spPr><p:txBody><a:bodyPr><a:normAutofit/></a:bodyPr><a:lstStyle/>{body}</p:txBody></p:sp>', any(r[1] for r in rs)); return i
    def text(s, x, y, w, h, paras, size=18, color='tx1', bold=None, name='Text', bg=None, anchor='t', align='l', pad=0, after=6, geom='rect', line=None):
        i = s.nid(); rs = [s.runs(p, size, color, bold) for p in ([paras] if isinstance(paras, str) else paras)]
        body = ''.join(f'<a:p><a:pPr algn="{align}"><a:spcAft><a:spcPts val="{after*100}"/></a:spcAft></a:pPr>{r[0]}</a:p>' for r in rs); q = round(pad*EMU)
        av = '<a:avLst><a:gd name="adj" fmla="val 6000"/></a:avLst>' if geom == 'roundRect' else '<a:avLst/>'
        s.wrap(lambda _: f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name} {i}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr>{xf(x,y,w,h)}<a:prstGeom prst="{geom}">{av}</a:prstGeom>{fill(bg)}{f"<a:ln w={chr(34)}12700{chr(34)}>{fill(line)}</a:ln>" if line else ""}</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="{q}" tIns="{q}" rIns="{q}" bIns="{q}" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle/>{body}</p:txBody></p:sp>', any(r[1] for r in rs)); return i
    def shape(s, x, y, w, h, bg, geom='rect', name='Shape'):
        i = s.nid(); av = '<a:avLst><a:gd name="adj" fmla="val 6000"/></a:avLst>' if geom == 'roundRect' else '<a:avLst/>'
        s.sh.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name} {i}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>{xf(x,y,w,h)}<a:prstGeom prst="{geom}">{av}</a:prstGeom>{fill(bg)}<a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>'); return i
    def eq(s, x, y, w, m, size=28, color='tx1', align='l', maxh=None):
        """Returns (id, height). Splits on ;\\quad into lines when it does not fit."""
        L = s.d.L; W = lambda q: width(aslist(parse(q, L))) * size / 72 * 1.18
        parts = [q.strip() for q in m.split(r';\quad')]; lines = [m] if W(m) <= w else parts
        while max(map(W, lines)) > w and size > 14: size -= 1
        hs = [tallness(aslist(parse(q, L))) * size / 72 * 1.12 + (.2 if len(lines) > 1 and tall(parse(q, L)) else .06) for k, q in enumerate(lines)]
        if maxh:
            while sum(hs) > maxh and size > 14: size -= 1; hs = [tallness(aslist(parse(q, L))) * size / 72 * 1.12 + (.2 if len(lines) > 1 and tall(parse(q, L)) else .06) for k, q in enumerate(lines)]
        i = s.nid(); jc = dict(l='left', ctr='center')[align]
        ps = ''.join(f'<a:p><a:pPr algn="{align}"><a:lnSpc><a:spcPct val="{115000 if len(lines) > 1 and tall(parse(q, L)) else 100000}"/></a:lnSpc></a:pPr><a14:m xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main"><m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"><m:oMathParaPr><m:jc m:val="{jc}"/></m:oMathParaPr><m:oMath>{omml(q, L, size*100, clr(color), True)}</m:oMath></m:oMathPara></a14:m></a:p>' for k, q in enumerate(lines))
        mk = lambda body: f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Equation {i}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr>{xf(x,y,w,sum(hs))}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle/>{body}</p:txBody></p:sp>'
        fb = ''.join(f'<a:p><a:pPr algn="{align}"/><a:r><a:rPr lang="en-US" sz="{max(14, size-6)*100}">{fill(color)}</a:rPr><a:t>{E_(plain(aslist(parse(q, L))), quote=False)}</a:t></a:r></a:p>' for q in lines)
        s.sh.append(f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"><mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">{mk(ps)}</mc:Choice><mc:Fallback>{mk(fb)}</mc:Fallback></mc:AlternateContent>')
        return i, sum(hs)
    def pic(s, path, x, y, w, h, alt=''):
        """Fits the picture inside the box, centred."""
        im = Image.open(path); r = im.width / im.height; W, H = (w, w / r) if w / r <= h else (h * r, h); i = s.nid(); n = s.d.media(path); rid = f'rId{len(s.rel)+3}'; s.rel.append((rid, 'image', f'../media/{n}'))
        s.sh.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{i}" name="Picture {i}" descr="{E_(alt, quote=True)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>{xf(x+(w-W)/2, y+(h-H)/2, W, H)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'); return i
    def table(s, x, y, w, rows, size=16, cols=None, rh=.5):
        i = s.nid(); n = len(rows[0]); cols = cols or [1]*n; tot = sum(cols); lg = 'es-AR' if s.d.L == 'es' else 'en-US'; o = ''
        for a, r in enumerate(rows):
            o += f'<a:tr h="{round(rh*EMU)}">'
            for b in range(n):
                t = r[b] if b < len(r) else ''; rr = ''.join(f'<a:r><a:rPr lang="{lg}" sz="{size*100}" b="{1 if a == 0 or b == 0 or q[0] == "b" else 0}">{fill("bg1" if a == 0 else "tx1")}</a:rPr><a:t>{E_(plain(aslist(parse(q[1], s.d.L))) if q[0] == "m" else q[1], quote=False)}</a:t></a:r>' for q in inline(t)) or f'<a:endParaRPr lang="{lg}" sz="{size*100}"/>'
                bd = ''.join(f'<a:{e} w="0"><a:noFill/></a:{e}>' for e in ('lnL', 'lnR', 'lnT')) + f'<a:lnB w="9525">{fill("bg2")}</a:lnB>'
                o += f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/><a:p>{rr}</a:p></a:txBody><a:tcPr anchor="ctr" marL="110000" marR="60000">{bd}{fill("tx2" if a == 0 else None)}</a:tcPr></a:tc>'
            o += '</a:tr>'
        g = ''.join(f'<a:gridCol w="{round(w*c/tot*EMU)}"/>' for c in cols)
        s.sh.append(f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{i}" name="Table {i}"/><p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>{xf(x,y,w,rh*len(rows),"p")}<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr firstRow="1"/><a:tblGrid>{g}</a:tblGrid>{o}</a:tbl></a:graphicData></a:graphic></p:graphicFrame>'); return i
    def timing(s):
        if not s.steps: return ''
        n = [2]; 
        def k(): n[0] += 1; return n[0]
        o = ''
        for ids in s.steps:
            e = ''.join(f'<p:par><p:cTn id="{k()}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" {"grpId=%s0%s " % (chr(34), chr(34)) if 0 else ""}nodeType="{"clickEffect" if j == 0 else "withEffect"}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="{k()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{i}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par>' for j, i in enumerate(ids))
            o += f'<p:par><p:cTn id="{k()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{k()}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{e}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        return f'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{o}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
    def xml(s): return f'{HD}<p:sld {NS}><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>{"".join(s.sh)}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>{s.timing()}</p:sld>'
def lay_ph(i, typ, idx, name, box, prompt, size=None, color=None, bold=None, anchor=None, align=None, bul=False):
    r = f'<a:lvl1pPr{f" algn={chr(34)}{align}{chr(34)}" if align else ""}{"" if bul else " marL=%s0%s indent=%s0%s" % ((chr(34),)*4)}>{"" if bul else "<a:buNone/>"}<a:defRPr{f" sz={chr(34)}{size*100}{chr(34)}" if size else ""}{f" b={chr(34)}{int(bold)}{chr(34)}" if bold is not None else ""}>{fill(color) if color else ""}</a:defRPr></a:lvl1pPr>' if size else ''
    return f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="{typ}"{f" idx={chr(34)}{idx}{chr(34)}" if idx else ""}/></p:nvPr></p:nvSpPr><p:spPr>{xf(*box)}</p:spPr><p:txBody><a:bodyPr lIns="0" rIns="0"{f" anchor={chr(34)}{anchor}{chr(34)}" if anchor else ""}><a:normAutofit/></a:bodyPr><a:lstStyle>{r}</a:lstStyle><a:p>{prompt}</a:p></p:txBody></p:sp>'
TI = (.6, .4, 12.1, .95)
class Deck:
    LAY = {'cover': 1, 'content': 2, 'title': 3, 'ask': 4}
    def __init__(s, L, title, footer): s.L, s.title, s.footer, s.S, s.md = L, title, footer, [], {}
    def slide(s, layout='title'): x = Slide(s, layout); s.S.append(x); return x
    def media(s, p):
        if p not in s.md: s.md[p] = f'image{len(s.md)+1}{os.path.splitext(p)[1]}'
        return s.md[p]
    def save(s, f):
        L = s.L; W = lambda a, b: a if L == 'es' else b; pr = lambda t: f'<a:r><a:rPr lang="{W("es-AR","en-US")}"/><a:t>{t}</a:t></a:r>'; n = len(s.S); Z = {}
        g0 = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
        th = lambda nm: f'{HD}<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="{nm}"><a:themeElements><a:clrScheme name="{nm}">' + ''.join(f'<a:{k}><a:srgbClr val="{v}"/></a:{k}>' for k, v in C.items()) + f'</a:clrScheme><a:fontScheme name="{nm}"><a:majorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme><a:fmtScheme name="Office"><a:fillStyleLst>' + '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'*3 + '</a:fillStyleLst><a:lnStyleLst>' + ''.join(f'<a:ln w="{w}"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>' for w in (6350, 12700, 19050)) + '</a:lnStyleLst><a:effectStyleLst>' + '<a:effectStyle><a:effectLst/></a:effectStyle>'*3 + '</a:effectStyleLst><a:bgFillStyleLst>' + '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'*3 + '</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>'
        ftr = lambda c: f'<p:sp><p:nvSpPr><p:cNvPr id="20" name="Footer"/><p:cNvSpPr txBox="1"/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr>{xf(.6, 6.98, 9, .3)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr lIns="0" tIns="0" bIns="0" anchor="ctr"/><a:lstStyle/><a:p><a:r><a:rPr lang="{W("es-AR","en-US")}" sz="1100">{fill(c)}</a:rPr><a:t>{E_(s.footer)}</a:t></a:r></a:p></p:txBody></p:sp><p:sp><p:nvSpPr><p:cNvPr id="21" name="Slide Number"/><p:cNvSpPr txBox="1"/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr>{xf(11.7, 6.98, 1, .3)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr rIns="0" tIns="0" bIns="0" anchor="ctr"/><a:lstStyle/><a:p><a:pPr algn="r"/><a:fld id="{{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}}" type="slidenum"><a:rPr lang="en-US" sz="1100">{fill(c)}</a:rPr><a:t>‹#›</a:t></a:fld></a:p></p:txBody></p:sp>'
        ttl = pr(W('Título', 'Title')); txt = pr(W('Texto', 'Text')); bg = lambda c: f'<p:bg><p:bgPr>{fill(c)}<a:effectLst/></p:bgPr></p:bg>'
        lays = [('Cover', 'title', bg('tx2') + '<p:spTree>' + g0 + lay_ph(2, 'ctrTitle', 0, 'Title', (.9, 1.75, 11.5, 1.7), ttl, 46, 'bg1', 1, 'b', 'l') + lay_ph(3, 'subTitle', 1, 'Subtitle', (.9, 3.6, 11, 1.1), txt, 22, 'bg2', 0, 't', 'l') + '</p:spTree>'),
                ('Title and content', 'obj', '<p:spTree>' + g0 + lay_ph(2, 'title', 0, 'Title', TI, ttl) + lay_ph(3, 'body', 1, 'Content', (.6, 1.6, 12.1, 5.1), txt) + ftr('accent6') + '</p:spTree>'),
                ('Title only', 'titleOnly', '<p:spTree>' + g0 + lay_ph(2, 'title', 0, 'Title', TI, ttl) + ftr('accent6') + '</p:spTree>'),
                ('Question for the class', 'obj', bg('tx2') + '<p:spTree>' + g0 + lay_ph(2, 'title', 0, 'Title', (.9, .7, 11.5, .8), ttl, 24, 'accent2', 1, 'b', 'l').replace(clr('accent2'), '<a:srgbClr val="FF9A5C"/>') + lay_ph(3, 'body', 1, 'Question', (.9, 1.6, 11.5, 2.4), txt, 36, 'bg1', 1, 't', 'l') + ftr('bg2') + '</p:spTree>')]
        lv = lambda sz, col, bul, m: f'<a:defRPr sz="{sz*100}" kern="1200">{fill(col)}<a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/><a:cs typeface="+mn-cs"/></a:defRPr>'
        Z['ppt/slideMasters/slideMaster1.xml'] = f'{HD}<p:sldMaster {NS}><p:cSld><p:bg><p:bgPr>{fill("bg1")}<a:effectLst/></p:bgPr></p:bg><p:spTree>{g0}{lay_ph(2, "title", 0, "Title", TI, ttl, anchor="b")}{lay_ph(3, "body", 1, "Text", (.6, 1.6, 12.1, 5.1), txt)}</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:sldLayoutIdLst>' + ''.join(f'<p:sldLayoutId id="{2147483649+i}" r:id="rId{i+1}"/>' for i in range(4)) + f'</p:sldLayoutIdLst><p:txStyles><p:titleStyle><a:lvl1pPr algn="l"><a:lnSpc><a:spcPct val="90000"/></a:lnSpc><a:defRPr sz="3400" b="1" kern="1200">{fill("tx1")}<a:latin typeface="+mj-lt"/><a:ea typeface="+mj-ea"/><a:cs typeface="+mj-cs"/></a:defRPr></a:lvl1pPr></p:titleStyle><p:bodyStyle><a:lvl1pPr marL="285750" indent="-285750" algn="l"><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="1000"/></a:spcAft><a:buClr>{clr("accent2")}</a:buClr><a:buFont typeface="Arial"/><a:buChar char="•"/>{lv(20, "tx1", 1, 0)}</a:lvl1pPr></p:bodyStyle><p:otherStyle><a:defPPr><a:defRPr lang="en-US"/></a:defPPr></p:otherStyle></p:txStyles></p:sldMaster>'
        rels = lambda R: f'{HD}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + ''.join(f'<Relationship Id="{i}" Type="{t if ":" in t else RT + t}" Target="{E_(u)}"/>' for i, t, u in R) + '</Relationships>'
        Z['ppt/slideMasters/_rels/slideMaster1.xml.rels'] = rels([(f'rId{i+1}', 'slideLayout', f'../slideLayouts/slideLayout{i+1}.xml') for i in range(4)] + [('rId5', 'theme', '../theme/theme1.xml')])
        for i, (nm, ty, x) in enumerate(lays, 1):
            Z[f'ppt/slideLayouts/slideLayout{i}.xml'] = f'{HD}<p:sldLayout {NS} type="{ty}" preserve="1"><p:cSld name="{nm}">{x}</p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'; Z[f'ppt/slideLayouts/_rels/slideLayout{i}.xml.rels'] = rels([('rId1', 'slideMaster', '../slideMasters/slideMaster1.xml')])
        Z['ppt/theme/theme1.xml'] = th('Dial 2027'); Z['ppt/theme/theme2.xml'] = th('Notes')
        nph = lambda i, t, x, b, body: f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{t}"/><p:cNvSpPr><a:spLocks noGrp="1"{" noRot=%s1%s noChangeAspect=%s1%s" % ((chr(34),)*4) if t == "sldImg" else ""}/></p:cNvSpPr><p:nvPr><p:ph type="{t}"{x}/></p:nvPr></p:nvSpPr><p:spPr>{b}</p:spPr>{body}</p:sp>'
        Z['ppt/notesMasters/notesMaster1.xml'] = f'{HD}<p:notesMaster {NS}><p:cSld><p:bg><p:bgPr>{fill("bg1")}<a:effectLst/></p:bgPr></p:bg><p:spTree>{g0}{nph(2, "sldImg", "", xf(.75, 1, 6, 3.375) + "<a:prstGeom prst=%srect%s><a:avLst/></a:prstGeom>" % (chr(34), chr(34)), "")}{nph(3, "body", " idx=%s1%s" % (chr(34), chr(34)), xf(.75, 4.6, 6, 4.6), "<p:txBody><a:bodyPr/><a:lstStyle/><a:p>" + txt + "</a:p></p:txBody>")}</p:spTree></p:cSld><p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/><p:notesStyle><a:lvl1pPr><a:defRPr sz="1200">{fill("tx1")}<a:latin typeface="+mn-lt"/></a:defRPr></a:lvl1pPr></p:notesStyle></p:notesMaster>'
        Z['ppt/notesMasters/_rels/notesMaster1.xml.rels'] = rels([('rId1', 'theme', '../theme/theme2.xml')])
        for i, x in enumerate(s.S, 1):
            Z[f'ppt/slides/slide{i}.xml'] = x.xml(); Z[f'ppt/slides/_rels/slide{i}.xml.rels'] = rels([('rId1', 'slideLayout', f'../slideLayouts/slideLayout{s.LAY[x.lay]}.xml'), ('rId2', 'notesSlide', f'../notesSlides/notesSlide{i}.xml')] + x.rel)
            nt = ''.join(f'<a:p><a:r><a:rPr lang="{W("es-AR","en-US")}"/><a:t>{E_(re.sub(r"[*$]", "", q), quote=False)}</a:t></a:r></a:p>' for q in (x.notes or ' ').split('\n'))
            Z[f'ppt/notesSlides/notesSlide{i}.xml'] = f'{HD}<p:notes {NS}><p:cSld><p:spTree>{g0}{nph(2, "sldImg", "", "", "")}{nph(3, "body", " idx=%s1%s" % (chr(34), chr(34)), "", "<p:txBody><a:bodyPr/><a:lstStyle/>" + nt + "</p:txBody>")}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>'
            Z[f'ppt/notesSlides/_rels/notesSlide{i}.xml.rels'] = rels([('rId1', 'notesMaster', '../notesMasters/notesMaster1.xml'), ('rId2', 'slide', f'../slides/slide{i}.xml')])
        secs = []
        for i, x in enumerate(s.S):
            if x.sec or not secs: secs.append((x.sec or 'Inicio', []))
            secs[-1][1].append(256 + i)
        sx = ''.join(f'<p14:section name="{E_(a, quote=True)}" id="{{{0x5E2C0000+j:08X}-4A6B-4C1D-9E2F-0123456789AB}}"><p14:sldIdLst>' + ''.join(f'<p14:sldId id="{q}"/>' for q in b) + '</p14:sldIdLst></p14:section>' for j, (a, b) in enumerate(secs))
        Z['ppt/presentation.xml'] = f'{HD}<p:presentation {NS} saveSubsetFonts="1"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:notesMasterIdLst><p:notesMasterId r:id="rId2"/></p:notesMasterIdLst><p:sldIdLst>' + ''.join(f'<p:sldId id="{256+i}" r:id="rId{i+10}"/>' for i in range(n)) + f'</p:sldIdLst><p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/><p:extLst><p:ext uri="{{521415D9-36F7-43E2-AB2F-B90AF26B5E84}}"><p14:sectionLst xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">{sx}</p14:sectionLst></p:ext></p:extLst></p:presentation>'
        Z['ppt/_rels/presentation.xml.rels'] = rels([('rId1', 'slideMaster', 'slideMasters/slideMaster1.xml'), ('rId2', 'notesMaster', 'notesMasters/notesMaster1.xml'), ('rId3', 'theme', 'theme/theme1.xml'), ('rId4', 'presProps', 'presProps.xml')] + [(f'rId{i+10}', 'slide', f'slides/slide{i+1}.xml') for i in range(n)])
        Z['ppt/presProps.xml'] = f'{HD}<p:presentationPr {NS}/>'
        Z['docProps/core.xml'] = f'{HD}<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>{E_(s.title)}</dc:title><dc:creator>Facundo Costarelli</dc:creator><dc:language>{W("es-AR","en-US")}</dc:language></cp:coreProperties>'
        Z['_rels/.rels'] = rels([('rId1', 'officeDocument', 'ppt/presentation.xml'), ('rId2', 'http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties', 'docProps/core.xml')])
        P = 'application/vnd.openxmlformats-officedocument.presentationml.'; ov = {'ppt/presentation.xml': P+'presentation.main+xml', 'ppt/presProps.xml': P+'presProps+xml', 'docProps/core.xml': 'application/vnd.openxmlformats-package.core-properties+xml'}
        for k in Z:
            for a, b in (('ppt/slides/s', 'slide'), ('ppt/slideLayouts/s', 'slideLayout'), ('ppt/slideMasters/s', 'slideMaster'), ('ppt/notesSlides/n', 'notesSlide'), ('ppt/notesMasters/n', 'notesMaster')):
                if k.startswith(a): ov[k] = P + b + '+xml'
            if k.startswith('ppt/theme/'): ov[k] = 'application/vnd.openxmlformats-officedocument.theme+xml'
        ct = f'{HD}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Default Extension="gif" ContentType="image/gif"/>' + ''.join(f'<Override PartName="/{k}" ContentType="{v}"/>' for k, v in ov.items()) + '</Types>'
        with zipfile.ZipFile(f, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('[Content_Types].xml', ct)
            for k, v in Z.items(): z.writestr(k, v)
            for p, nm in s.md.items(): z.write(p, 'ppt/media/' + nm)
