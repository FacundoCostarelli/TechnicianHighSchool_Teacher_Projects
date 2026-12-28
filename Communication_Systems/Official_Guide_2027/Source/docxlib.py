"""Small helpers over python-docx: styles, equations, tables and figures."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import qn, nsdecls
from PIL import Image
from mathx import omml, inline
from dsl import tx
INK, MUT, OR, GR = RGBColor(0x14,0x21,0x3d), RGBColor(0x5c,0x67,0x7d), RGBColor(0xb8,0x44,0x0a), RGBColor(0x0a,0x7d,0x66)
M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
def W(L, es, en): return es if L == 'es' else en
class Doc:
    def __init__(s, L, title, sub='', kicker='', year=2027):
        s.L = L; d = s.d = Document(); c = d.sections[0]; c.page_width, c.page_height = Cm(21), Cm(29.7); c.left_margin = c.right_margin = Cm(2); c.top_margin = Cm(1.8); c.bottom_margin = Cm(1.8); s.width = 17
        for n, z, col, b, sb, sa in (('Normal', 11, INK, 0, 0, 5), ('Title', 26, INK, 1, 0, 4), ('Heading 1', 19, INK, 1, 6, 6), ('Heading 2', 14, OR, 1, 12, 4), ('Heading 3', 12, INK, 1, 10, 3), ('List Bullet', 11, INK, 0, 0, 3), ('Caption', 9.5, MUT, 0, 2, 8)):
            t = d.styles[n]; t.font.name = 'Calibri'; t.font.size = Pt(z); t.font.color.rgb = col; t.font.bold = bool(b); t.font.italic = False; t.paragraph_format.space_before = Pt(sb); t.paragraph_format.space_after = Pt(sa); r = t.element.get_or_add_rPr(); f = r.find(qn('w:rFonts'))
            for a in ('asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme'):
                if f is not None and f.get(qn('w:'+a)): del f.attrib[qn('w:'+a)]
            f.set(qn('w:hAnsi'), 'Calibri'); lg = OxmlElement('w:lang'); lg.set(qn('w:val'), W(L, 'es-AR', 'en-US')); r.append(lg)
            if n == 'Title':
                b_ = t.element.pPr.find(qn('w:pBdr')); 
                if b_ is not None: t.element.pPr.remove(b_)
        d.core_properties.title = title; d.core_properties.author = 'Facundo Costarelli'; d.core_properties.language = W(L, 'es-AR', 'en-US'); d.core_properties.comments = ''
        if kicker: s.p(f'**{kicker}**', color=OR)
        d.add_paragraph(title, 'Title')
        if sub: s.p(sub, size=13, color=MUT)
        p = c.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.LEFT; r = p.add_run(W(L, f'Sistemas de Comunicaciones {year} · Instituto Industrial Luis A. Huergo · página ', f'Communication Systems {year} · Instituto Industrial Luis A. Huergo · page ')); r.font.size = Pt(9); r.font.color.rgb = MUT; s.field(p, 'PAGE', 9)
    def field(s, p, code, size=None):
        for t, v in (('begin', 0), (None, code), ('separate', 0), ('t', '1'), ('end', 0)):
            r = p.add_run(); 
            if size: r.font.size = Pt(size); r.font.color.rgb = MUT
            if t == 't': r.text = v
            elif t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r._r.append(e)
            else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = v; r._r.append(e)
    def toc(s): p = s.d.add_paragraph(); s.field(p, 'TOC \\o "1-1" \\h \\z \\u')
    def runs(s, p, t, size=None, color=None, bold=False):
        for x in inline(t):
            if x[0] == 'm': p._p.append(parse_xml(f'<m:oMath {M}>{omml(x[1], s.L)}</m:oMath>')); continue
            r = p.add_run(x[1]); r.bold = True if x[0] == 'b' or bold else None; r.italic = True if x[0] == 'i' else None
            if size: r.font.size = Pt(size)
            if color is not None: r.font.color.rgb = color
        return p
    def p(s, t, style=None, **k): return s.runs(s.d.add_paragraph(style=style), t, **k)
    def h(s, t, n=1, br=False):
        p = s.runs(s.d.add_paragraph(style=f'Heading {n}'), t); p.paragraph_format.page_break_before = br; return p
    def b(s, t): return s.p(t, 'List Bullet')
    def eq(s, m, indent=.9):
        for q in (m.split(r';\quad') if len(m) > 88 else [m]):
            p = s.d.add_paragraph(); p.paragraph_format.left_indent = Cm(indent); p.paragraph_format.space_after = Pt(4); p._p.append(parse_xml(f'<m:oMathPara {M}><m:oMathParaPr><m:jc m:val="left"/></m:oMathParaPr><m:oMath>{omml(q.strip(), s.L)}</m:oMath></m:oMathPara>'))
    def shade(s, p, hexc):
        p._p.get_or_add_pPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hexc}"/>'))
        pr = p._p.pPr; sh = pr[-1]; pr.remove(sh); i = next((k for k, e in enumerate(pr) if e.tag in (qn('w:spacing'), qn('w:ind'), qn('w:jc'), qn('w:rPr'))), len(pr)); pr.insert(i, sh); return p
    def box(s, t, hexc='FFF0E6', **k): p = s.p(t, **k); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(8); return s.shade(p, hexc)
    def step(s, i, t): p = s.d.add_paragraph(); p.paragraph_format.left_indent = Cm(.9); p.paragraph_format.first_line_indent = Cm(-.9); p.paragraph_format.tab_stops.add_tab_stop(Cm(.9)); p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2); r = p.add_run(f'{i}.\t'); r.bold = True; r.font.color.rgb = OR; return s.runs(p, t)
    def img(s, path, w=None, alt='', cap=None):
        i = Image.open(path); w = min(w or s.width, i.width / 200 * 2.54 * 1.0); p = s.d.add_paragraph(); p.paragraph_format.keep_with_next = bool(cap); r = p.add_run(); r.add_picture(path, width=Cm(w)); r._r.xpath('.//wp:docPr')[0].set('descr', alt)
        if cap: s.p(cap, 'Caption')
    def table(s, rows, widths=None, size=10):
        t = s.d.add_table(len(rows), len(rows[0])); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.LEFT; t.autofit = widths is None
        pr = t._tbl.tblPr; pr.append(parse_xml(f'<w:tblBorders {nsdecls("w")}>' + ''.join(f'<w:{e} w:val="{"single" if e in ("bottom","insideH") else "nil"}" w:sz="4" w:color="D5DBE3"/>' for e in ('top','left','bottom','right','insideH','insideV')) + '</w:tblBorders>'))
        for i, r in enumerate(rows):
            tr = t.rows[i]._tr.get_or_add_trPr(); tr.append(OxmlElement('w:cantSplit'))
            if i == 0: tr.append(OxmlElement('w:tblHeader'))
            for j, c in enumerate(r + ['']*(len(rows[0])-len(r))):
                e = t.cell(i, j); q = e.paragraphs[0]; q.paragraph_format.space_after = Pt(2); q.paragraph_format.space_before = Pt(2)
                if widths: e.width = Cm(widths[j])
                s.runs(q, c, size=size, color=RGBColor(255,255,255) if i == 0 else None, bold=i == 0)
                if i == 0: e._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="14213D"/>'))
        s.d.add_paragraph().paragraph_format.space_after = Pt(2); return t
    def save(s, f): s.d.save(f)
