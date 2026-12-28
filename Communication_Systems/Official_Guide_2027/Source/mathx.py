"""Small LaTeX subset -> MathML (web) and OMML (Word and PowerPoint)."""
import re, html
SYM = {'cdot':'·','times':'×','approx':'≈','le':'≤','ge':'≥','ne':'≠','Rightarrow':'⇒','to':'→','pm':'±','mp':'∓','infty':'∞','oplus':'⊕','sum':'∑','int':'∫','propto':'∝','ll':'≪','gg':'≫','dots':'…','circ':'°','angle':'∠','quad':'\u2003','partial':'∂','lt':'<','gt':'>','iff':'⇔'}
FUN = {'log':'log','ln':'ln','cos':'cos','sin':('sen','sin'),'tan':('tg','tan'),'atan':('arctg','arctan'),'exp':'exp','sinc':'sinc','max':('máx','max'),'min':('mín','min')}
TOK = re.compile(r'\\u\{([^{}]*)\}|\\text\{([^{}]*)\}|\\([A-Za-z]+)|\\([,;% {}])|(\d+(?:[.,]\d+)*)|([{}^_])|(\s+)|(.)', re.S)
def loc(s, L):
    """[[es|en]] picks a language; 3.5 becomes 3,5 in Spanish (802{.}11 stays)."""
    s = re.sub(r'\[\[(.*?)\|(.*?)\]\]', lambda m: m[1] if L == 'es' else m[2], s)
    if L == 'es': s = re.sub(r'(?<=\d)\.(?=\d)', ',', s)
    return s.replace('{.}', '.')
def parse(s, L):
    t = [m for m in TOK.finditer(loc(s, L))]; p = [0]
    def atom():
        m = t[p[0]]; p[0] += 1
        if m[1] is not None: return ('u', m[1])
        if m[2] is not None: return ('t', m[2])
        if m[4] and m[4] in '{}': return ('o', m[4])
        if m[4]: return ('sp', {',':'\u2009',';':'\u2005','%':'%',' ':'\u00a0'}[m[4]]) if m[4] != '%' else ('o', '%')
        if m[5]: return ('n', m[5])
        if m[3]:
            c = m[3]
            if c == 'frac': return ('frac', arg(), arg())
            if c == 'sqrt': return ('sqrt', arg())
            if c in ('bar', 'overline'): return ('bar', arg())
            if c in ('left', 'right'): return ('skip',)
            if c in FUN: return ('f', FUN[c] if isinstance(FUN[c], str) else FUN[c][L == 'en'])
            if c in SYM: return ('o', SYM[c]) if c not in ('infty', 'quad', 'circ') else (('i', SYM[c]) if c != 'quad' else ('sp', '\u2003'))
            raise ValueError('unknown command \\' + c + ' in ' + s)
        if m[6] == '{': p[0] -= 1; return ('row', group())
        if m[7]: return ('skip',)
        ch = m[8]
        if ch is None: raise ValueError('unexpected ' + m[0] + ' in ' + s)
        if ch.isalpha() or ch in "°'∞Ω": return ('i', ch)
        return ('o', {'-': '−', '*': '·'}.get(ch, ch))
    def arg():
        while t[p[0]][7]: p[0] += 1
        return ('row', group()) if t[p[0]][6] == '{' else atom()
    def group():
        p[0] += 1; r = seq(True); return pair(r)
    def seq(close=False):
        out = []
        while p[0] < len(t):
            m = t[p[0]]
            if m[6] == '}':
                if not close: raise ValueError('extra } in ' + s)
                p[0] += 1; return out
            if m[6] in ('^', '_'):
                k = m[6]; p[0] += 1; a = arg()
                while out and out[-1][0] == 'skip': out.pop()
                b = out.pop() if out else ('row', [])
                sub = sup = None
                if b[0] == 'ss' and b[2 if k == '_' else 3] is None: b, sub, sup = b[1], b[2], b[3]
                if k == '_': sub = a
                else: sup = a
                out.append(('ss', b, sub, sup)); continue
            a = atom()
            if a[0] != 'skip': out.append(a)
        if close: raise ValueError('missing } in ' + s)
        return out
    return pair(seq())
def tall(n): return isinstance(n, (tuple, list)) and (n[:1] == ('frac',) or any(tall(x) for x in n))
def pair(a):
    """Brackets around a fraction become one stretchy node."""
    i = 0; a = list(a)
    while i < len(a):
        if a[i] in (('o', '('), ('o', '[')):
            o = a[i][1]; c = {'(': ')', '[': ']'}[o]; d = 0
            for j in range(i, len(a)):
                b = a[j][1] if a[j][0] == 'ss' else a[j]
                if b == ('o', o): d += 1
                if b == ('o', c):
                    d -= 1
                    if d == 0:
                        if tall(a[i+1:j]):
                            q = ('par', o, c, ('row', pair(a[i+1:j]))); a[i:j+1] = [q if a[j][0] != 'ss' else ('ss', q, a[j][2], a[j][3])]
                        break
        i += 1
    return a
E_ = html.escape
def word(n):
    """Letters-only group used as a label (f_{OL}) is upright text."""
    if n and n[0] == 'row' and len(n[1]) > 1 and all(x[0] in ('i', 'n') or (x[0] == 'o' and x[1] in ',./') for x in n[1]) and any(x[0] == 'i' for x in n[1]): return ''.join(x[1] for x in n[1])
def mml(n):
    k = n[0]
    if k == 'row':
        o = ''; p = None
        for x in n[1]:  # a sign after an operator, a bracket or a space is unary
            m = mml(x); o += m.replace('<mo', '<mo form="prefix"', 1) if x[0] == 'o' and x[1] in '-−+±' and (p is None or p[0] == 'sp' or p[0] == 'o' and p[1] not in ')]|!%') else m; p = x
        return '<mrow>' + o + '</mrow>'
    if k == 'n': return f'<mn>{n[1]}</mn>'
    if k == 'i': return f'<mi>{E_(n[1])}</mi>'
    if k == 'o':
        st = ' stretchy="false"' if n[1] in '()[]|{}' else ''
        return f'<mo{st}>{E_(n[1])}</mo>'
    if k == 'u': return f'<mspace width="0.18em"/><mtext>{E_(n[1])}</mtext>'
    if k == 't': return f'<mtext>{E_(n[1]).replace(" ", chr(160))}</mtext>'
    if k == 'sp': return f'<mspace width="{ {chr(0x2009):"0.17em",chr(0x2005):"0.3em",chr(0x2003):"1em"}.get(n[1],"0.3em")}"/>'
    if k == 'f': return f'<mspace width="0.12em"/><mi mathvariant="normal">{n[1]}</mi><mspace width="0.12em"/>'
    if k == 'frac': return f'<mfrac>{mml(n[1])}{mml(n[2])}</mfrac>'
    if k == 'par': return f'<mrow><mo stretchy="true">{n[1]}</mo>{mml(n[3])}<mo stretchy="true">{n[2]}</mo></mrow>'
    if k == 'sqrt': return f'<msqrt>{mml(n[1])}</msqrt>'
    if k == 'bar': return f'<mover accent="true">{mml(n[1])}<mo>¯</mo></mover>'
    if k == 'ss':
        s = lambda x: f'<mtext>{E_(word(x))}</mtext>' if word(x) else mml(x)
        b = mml(n[1]) if n[1][0] != 'f' else f'<mi mathvariant="normal">{n[1][1]}</mi>'
        if n[1][0] == 'u': b = f'<mtext>{E_(n[1][1])}</mtext>'
        if n[2] is None: return f'<msup>{b}{s(n[3])}</msup>'
        if n[3] is None: return f'<msub>{b}{s(n[2])}</msub>'
        return f'<msubsup>{b}{s(n[2])}{s(n[3])}</msubsup>'
    raise ValueError(k)
def mathml(s, L, display=False):
    return f'<math{" display=\"block\"" if display else ""}>{mml(('row', parse(s, L)))}</math>'
def omml(s, L, sz=None, color=None, ppt=False):
    """Returns the inside of <m:oMath>. For PowerPoint, run properties are a:rPr."""
    def r(x, nor=False, op=False):
        if ppt:
            fill = f'<a:solidFill>{color}</a:solidFill>' if color else ''
            rp = f'<a:rPr lang="{"es-AR" if L=="es" else "en-US"}" sz="{sz or 1800}" i="{0 if nor or op else 1}">{fill}<a:latin typeface="Cambria Math"/><a:ea typeface="Cambria Math"/></a:rPr>'
        else: rp = '<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
        return f'<m:r><m:rPr>{"<m:nor/>" if nor and not ppt else ""}<m:sty m:val="{"p" if nor or op else "i"}"/></m:rPr>{rp}<m:t xml:space="preserve">{E_(x)}</m:t></m:r>'.replace('<m:nor/><m:sty m:val="p"/>', '<m:nor/>')
    def g(n):
        k = n[0]
        if k == 'row': return ''.join(map(g, n[1]))
        if k == 'i': return r(n[1], n[1] in '°Ω∞')
        if k in ('n', 'o'): return r(n[1], op=True)
        if k == 'sp': return r(n[1], True)
        if k == 'u': return r('\u2009' + n[1], True)
        if k == 't': return r(n[1], True)
        if k == 'f': return r('\u2009' + n[1] + '\u2009', True)
        if k == 'frac': return f'<m:f><m:num>{g(n[1])}</m:num><m:den>{g(n[2])}</m:den></m:f>'
        if k == 'par': return f'<m:d><m:dPr><m:begChr m:val="{n[1]}"/><m:endChr m:val="{n[2]}"/></m:dPr><m:e>{g(n[3])}</m:e></m:d>'
        if k == 'sqrt': return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{g(n[1])}</m:e></m:rad>'
        if k == 'bar': return f'<m:acc><m:accPr><m:chr m:val="̅"/></m:accPr><m:e>{g(n[1])}</m:e></m:acc>'
        if k == 'ss':
            s = lambda x: r(word(x), True) if word(x) else g(x)
            b = g(n[1]) if n[1][0] not in ('u', 'f') else r(n[1][1], True)
            if n[2] is None: return f'<m:sSup><m:e>{b}</m:e><m:sup>{s(n[3])}</m:sup></m:sSup>'
            if n[3] is None: return f'<m:sSub><m:e>{b}</m:e><m:sub>{s(n[2])}</m:sub></m:sSub>'
            return f'<m:sSubSup><m:e>{b}</m:e><m:sub>{s(n[2])}</m:sub><m:sup>{s(n[3])}</m:sup></m:sSubSup>'
    return ''.join(map(g, parse(s, L)))
def inline(s):
    """Splits text into ('t',text) ('b',bold) ('i',italic) ('m',math) ('a',label,href)."""
    out = []
    for m in re.finditer(r'\$([^$]+)\$|\*\*(.+?)\*\*|__(.+?)__|\[([^\]\[]+)\]\(([^)]+)\)|((?:(?!\$|\*\*|__|\[[^\]\[]+\]\().)+|.)', s, re.S):
        if m[1]: out.append(('m', m[1]))
        elif m[2]:
            for x in inline(m[2]): out.append(('b', x[1]) if x[0] == 't' else x)
        elif m[3]: out.append(('i', m[3]))
        elif m[4]: out.append(('a', m[4], m[5]))
        else: out.append(('t', m[6]))
    return out
