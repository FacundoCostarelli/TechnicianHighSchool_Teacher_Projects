import base64, html, os, sys
from mathx import mathml, inline
from dsl import tx, exercises
from theory import chapter
E_ = html.escape
def W(L, es, en): return es if L == 'es' else en
def T(s, L):
    o = ''
    for x in inline(s):
        k = x[0]
        o += {'t': lambda: E_(x[1]), 'b': lambda: f'<strong>{E_(x[1])}</strong>', 'i': lambda: f'<em>{E_(x[1])}</em>', 'm': lambda: mathml(x[1], L), 'a': lambda: f'<a href="{E_(x[2])}">{E_(x[1])}</a>'}[k]()
    return o
def img(path, alt): return f'<img alt="{E_(alt, quote=True)}" src="data:image/svg+xml;base64,{base64.b64encode(open(path, "rb").read()).decode()}">'
def D(m, L): return '<div class="m">' + ''.join(f'<span>{mathml(p + (";" if i < m.count(chr(59) + chr(92) + "quad") else ""), L, True)}</span>' for i, p in enumerate(m.split(r';\quad'))) + '</div>'
def steps(S, L): return '<ol class="steps">' + ''.join(f'<li><p>{T(c, L)}</p>{D(m, L) if m else ""}</li>' for c, m in S) + '</ol>'
def theory_html(n, L):
    B = chapter(n, L); o = []; i = 0; g = [b[1] for b in B if b[0] == 'goal']; ck = [b for b in B if b[0] == 'check']
    while i < len(B):
        b = B[i]; k = b[0]
        if k == 'title': o.append(f'<header class="ch"><p class="num">{W(L, "Capítulo", "Chapter")} {n}</p><h1>{T(b[1], L)}</h1>')
        elif k == 'intro': o.append(f'<p class="lead">{T(b[1], L)}</p></header><div class="goals"><h2>{W(L, "Al terminar vas a poder", "By the end you will be able to")}</h2><ul>' + ''.join(f'<li>{T(x, L)}</li>' for x in g) + '</ul></div>')
        elif k == 'h': o.append(f'<h2>{T(b[1], L)}</h2>')
        elif k == 'p': o.append(f'<p>{T(b[1], L)}</p>')
        elif k == 'b':
            o.append('<ul>')
            while i < len(B) and B[i][0] == 'b': o.append(f'<li>{T(B[i][1], L)}</li>'); i += 1
            o.append('</ul>'); continue
        elif k == 'm': o.append(f'<div class="formula">{D(b[1], L)}' + (f'<p>{T(b[2], L)}</p>' if b[2] else '') + '</div>')
        elif k == 'fig': o.append(f'<figure>{img(f"assets/fig/{b[1]}_{L}.svg", b[2])}<figcaption>{T(b[2], L)}</figcaption></figure>')
        elif k == 'sim': o.append(f'<section class="sim"><h3>{W(L, "Simulación interactiva", "Interactive simulation")}</h3><p>{T(b[2], L)}</p><div data-sim="{b[1]}" data-title="{E_(b[2], quote=True)}"></div></section>')
        elif k == 'table': r = b[1]; o.append('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{T(c, L)}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{T(c, L)}</td>' for c in q + ['']*(len(r[0])-len(q))) + '</tr>' for q in r[1:]) + '</tbody></table></div>')
        elif k == 'key': o.append(f'<div class="key"><b>{W(L, "Idea clave", "Key idea")}</b><p>{T(b[1], L)}</p></div>')
        elif k == 'did': o.append(f'<div class="did"><b>{W(L, "¿Sabías que…?", "Did you know?")}</b><p>{T(b[1], L)}</p></div>')
        elif k == 'ex': o.append(f'<section class="ex"><h3><span>{W(L, "Ejemplo resuelto", "Worked example")}</span> {T(b[1], L)}</h3>' + ''.join(f'<p>{T(q, L)}</p>' for q in b[2]) + steps(b[3], L) + ''.join(f'<p class="ans">{T(a, L)}</p>' for a in b[4]) + '</section>')
        elif k == 'deep': o.append(f'<details class="deep"><summary><span>{W(L, "Más a fondo · nivel universitario", "Going deeper · university level")}</span> {T(b[1], L)}</summary>' + ''.join(f'<p>{T(x[1], L)}</p>' if x[0] == 'p' else f'<div class="formula">{D(x[1], L)}' + (f'<p>{T(x[2], L)}</p>' if x[2] else '') + '</div>' for x in b[2]) + '</details>')
        elif k == 'check' and b is ck[0]: o.append(f'<section class="checks"><h2>{W(L, "Comprobá lo que aprendiste", "Check what you have learned")}</h2>' + ''.join(f'<details><summary>{T(q[1], L)}</summary><p>{T(q[2], L)}</p></details>' for q in ck) + '</section>')
        elif k == 'ref': o.append(f'<p class="ref"><b>{W(L, "Para seguir leyendo", "Further reading")}.</b> {T(b[1], L)}</p>')
        i += 1
    return '\n'.join(o)
LV = {'b': ('Básico', 'Basic'), 'i': ('Intermedio', 'Intermediate'), 'a': ('Integrador', 'Comprehensive')}
def exfig(e, L, key='f'): return f'<figure>{img(f"assets/ex/{e["n"]}{"s" if key == "fs" else ""}_{L}.svg", tx(e["t"], L))}</figure>' if e[key] else ''
def ex_html(ES, L, solved):
    o = []
    for e in ES:
        o.append(f'<article class="pr" id="{"r" if solved else "p"}{e["n"].replace(".", "-")}"><h3><b>{e["n"]}</b> {T(tx(e["t"], L), L)} <span class="lv {e["lv"]}">{LV[e["lv"]][L == "en"]}</span></h3>' + ''.join(f'<p>{T(tx(q, L), L)}</p>' for q in e['q']) + exfig(e, L))
        A = ' '.join(T(tx(a, L), L) for a in e['a'])
        if solved: o.append(steps([(tx(c, L), m) for c, m in e['s']], L) + exfig(e, L, 'fs') + f'<p class="ans"><b>{W(L, "Respuesta", "Answer")}:</b> {A}</p>')
        else: o.append(f'<details class="an"><summary>{W(L, "Ver respuesta", "Show answer")}</summary><p>{A}</p></details><p class="go"><a href="#s{e["ch"]}" data-to="r{e["n"].replace(".", "-")}">{W(L, "Ver resolución paso a paso", "See the step-by-step solution")}</a></p>')
        o.append('</article>')
    return ''.join(o)
def page(L):
    ES = [e for n in range(1, 11) for e in (exercises(f'content/e{n:02d}.txt') if os.path.exists(f'content/e{n:02d}.txt') else [])]
    names = [chapter(n, L)[0][1] for n in range(1, 11)]; sec = []
    for n in range(1, 11):
        X = [e for e in ES if e['ch'] == n]; H = lambda t, p: f'<header class="ch"><p class="num">{W(L, "Capítulo", "Chapter")} {n} · {t}</p><h1>{T(names[n-1], L)}</h1><p class="lead">{p}</p></header>'
        sec.append(f'<main class="pg t" id="t{n}">{theory_html(n, L)}</main>')
        sec.append(f'<main class="pg e" id="e{n}">{H(W(L, "Guía de ejercicios", "Exercise guide"), W(L, "Intentá resolverlos antes de mirar la respuesta. Los datos y las fórmulas que necesitás están en la teoría del capítulo.", "Try to solve them before looking at the answer. The data and formulas you need are in the theory of the chapter."))}{ex_html(X, L, 0)}</main>')
        sec.append(f'<main class="pg s" id="s{n}">{H(W(L, "Guía resuelta", "Solved guide"), W(L, "Todos los ejercicios, paso a paso.", "Every exercise, step by step."))}{ex_html(X, L, 1)}</main>')
    title = W(L, 'Guía oficial 2027 · Sistemas de Comunicaciones', 'Official guide 2027 · Communication Systems')
    dial = ''.join(f'<a href="#t{n}" data-c="{n}" title="{E_(names[n-1], quote=True)}"><i></i><b>{n}</b><span>{T(SHORT[n-1][L == "en"], L)}</span></a>' for n in range(1, 11))
    lvl = W(L, 'Nivel: escuela secundaria técnica. El contenido es de nivel universitario, explicado y adaptado para secundaria.', 'Level: technical secondary school. The content is university level, explained and adapted for secondary school.')
    home = f'''<main class="pg h" id="h"><header class="ch home"><p class="num">Instituto Industrial Luis A. Huergo · 2027</p><h1>{W(L, "Sistemas de Comunicaciones", "Communication Systems")}</h1><p class="lead">{W(L, "Guía oficial de la materia: teoría con simulaciones, ejercicios con respuesta y todas las resoluciones paso a paso.", "Official course guide: theory with simulations, exercises with answers and every solution step by step.")}</p><p class="lvl">{lvl}</p></header>
<h2>{W(L, "El año en diez capítulos", "The year in ten chapters")}</h2><ol class="toc">{"".join(f'<li><a href="#t{n}">{T(names[n-1], L)}</a><small>{WHEN[n-1][L == "en"]}</small></li>' for n in range(1, 11))}</ol>
<h2>{W(L, "Cómo usar la guía", "How to use the guide")}</h2><ul><li>{W(L, "Arriba tenés un dial: cada número es un capítulo.", "The dial at the top works like a radio: each number is a chapter.")}</li><li>{W(L, "Los botones Teoría, Ejercicios y Resueltos cambian de sección sin salir del capítulo.", "The Theory, Exercises and Solved buttons switch section without leaving the chapter.")}</li><li>{W(L, "En las simulaciones mové los controles: todo se recalcula en el momento.", "Move the controls in the simulations: everything is recalculated on the spot.")}</li><li>{W(L, "Los recuadros «Más a fondo» son para quien quiera ver cómo se trata el tema en la universidad. No se toman en los parciales.", "The “Going deeper” boxes are for those who want to see how the topic is treated at university. They are not part of the exams.")}</li></ul>
<h2>{W(L, "Sobre este material", "About this material")}</h2><p>{W(L, "Preparada por el Ing. y Prof. Facundo Costarelli a partir de los apuntes de clase de la materia, que incluyen los del Ing. y Prof. Adrián Darío Rosa. Los contenidos siguen a L. W. Couch, <em>Sistemas de comunicación digitales y analógicos</em> (7.ª ed.) y a A. B. Carlson y P. B. Crilly, <em>Communication Systems</em> (5.ª ed.). Los ejercicios adaptan, con datos y redacción propios, guías y evaluaciones de la materia y problemas trabajados en Sistemas de Comunicaciones de la UTN FRBA. Todas las figuras y simulaciones se hicieron para esta guía.", "Prepared by Facundo Costarelli, Engineer and Teacher, from the class notes of the course, which include those of Adrián Darío Rosa, Engineer and Teacher. The contents follow L. W. Couch, <em>Digital and Analog Communication Systems</em> (7th ed.) and A. B. Carlson and P. B. Crilly, <em>Communication Systems</em> (5th ed.). The exercises adapt, with original data and wording, course guides and assessments and problems worked on in Communication Systems at UTN FRBA. All figures and simulations were made for this guide.")}</p></main>'''
    return f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{open("assets/style.css", encoding="utf8").read()}</style></head><body>
<nav class="top"><a class="brand" href="#h">{W(L, "Sistemas de Comunicaciones", "Communication Systems")} <b>2027</b></a><div class="tabs"><a data-k="t">{W(L, "Teoría", "Theory")}</a><a data-k="e">{W(L, "Ejercicios", "Exercises")}</a><a data-k="s">{W(L, "Resueltos", "Solved")}</a></div><div class="dial" id="dial">{dial}<u id="needle"></u></div></nav>
{home}{"".join(sec)}<footer class="pn"><a id="prev"></a><a id="next"></a></footer>
<script>{open("assets/page.js", encoding="utf8").read()}</script><script>{open("assets/sims.js", encoding="utf8").read()}</script></body></html>'''
SHORT = [('Sistemas y dB', 'Systems and dB'), ('Señales', 'Signals'), ('AM', 'AM'), ('DBL y BLU', 'DSB and SSB'), ('Receptor', 'Receiver'), ('FM y PM', 'FM and PM'), ('Antenas', 'Antennas'), ('PCM y TDM', 'PCM and TDM'), ('OOK a MSK', 'OOK to MSK'), ('QPSK a 5G', 'QPSK to 5G')]
WHEN = [('marzo', 'March'), ('marzo y abril', 'March and April'), ('abril y mayo', 'April and May'), ('mayo', 'May'), ('mayo y junio', 'May and June'), ('junio y julio', 'June and July'), ('primera semana de agosto', 'first week of August'), ('agosto', 'August'), ('septiembre y principios de octubre', 'September and early October'), ('octubre y noviembre', 'October and November')]
if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    for L in ('es', 'en'):
        h = page(L); open(f'out/guide_{L}.html', 'w', encoding='utf8', newline='\n').write(h); print(L, len(h)//1024, 'KB')
