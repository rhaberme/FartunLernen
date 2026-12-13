#!/usr/bin/env python3
"""Erzeugt die leichten Lern- und Arbeitsblätter mit Lösungen als HTML (danach -> PDF).

Gleiche Themen wie gen.py, aber kleinere Schritte und Lückenaufgaben. Hilfsfunktionen kommen aus gen.py.
"""
import os

from gen import BLAU, LILA, OUT, ROT, blatt, doc, f, fr, plot, rt, sp

EXTRA = """
<style>
body { font-size: 11.2pt; line-height: 1.42; }
.merk { background: #eaf6ee; border-color: #9accaa; }
.mini { background: #f5f6f8; }
.f { font-size: 12.5pt; }
.luecke { display: inline-block; border-bottom: 1px solid #333; min-width: 38px; height: 1.05em; vertical-align: baseline; }
.lang { min-width: 90px; }
.kurz .luecke { min-width: 27px; }
.kurz .lang { min-width: 78px; }
table.w td { height: 30px; }
.schritt { display: grid; grid-template-columns: 26px 1fr; gap: 2px 6px; margin: 4px 0; }
.schritt > b { color: #123b6d; }
</style>
"""
_ = '<span class="luecke"></span>'
__ = '<span class="luecke lang"></span>'


def schritte(*zeilen):
    return '<div class="schritt">' + ''.join(f'<b>{i}.</b><div>{z}</div>' for i, z in enumerate(zeilen, 1)) + '</div>'


def lernblatt(nr, titel, cls, inhalt, check, antwort):
    return f"""<div class="page"><h1>Lernblatt {nr} · {titel} <small>leicht erklärt, Schritt für Schritt</small></h1>
<div class="{cls}">{inhalt}</div>
<div class="box mini"><b>Kurz-Check:</b> {check}<br><span class="small">Lösung: {antwort}</span></div></div>"""


def tab(kopf, zeilen, leer, breite=30):
    """Tabelle mit ausgefüllter erster Spalte und leeren Spalten zum Ausfüllen"""
    return ('<table class="w" style="margin-top:5px"><tr>' + f'<th style="width:{breite}%">{kopf[0]}</th>'
            + ''.join(f'<th>{k}</th>' for k in kopf[1:]) + '</tr>'
            + ''.join(f'<tr><td>{"abcdefgh"[i]}) {f(z)}</td>{"<td></td>" * leer}</tr>' for i, z in enumerate(zeilen)) + '</table>')


def bild(fn, farbe=LILA, u=15, r=4, bereich=None):
    return plot(-r, r, -r, r, u=u, funcs=[(fn, farbe, '', None, *([bereich] if bereich else []))])


# ================================================================ LERNBLÄTTER
lern = EXTRA + lernblatt(1, 'Globaler Verlauf', 'poly', f"""
<h2 class="poly">Worum geht es?</h2>
Wir wollen wissen: Kommt der Graph links von <b>oben</b> oder von <b>unten</b>? Und wohin geht er rechts?
Dafür brauchst du <b>nur den Teil mit der höchsten Hochzahl</b>. Den Rest kannst du ignorieren.
<h2 class="poly">Zwei Fragen reichen</h2>
<div class="cols">
<div class="box key"><b>Frage 1: Plus oder Minus davor?</b><br>Das sagt dir, was <b>rechts</b> passiert.<br>Plus → rechts nach <b>oben</b> ↗<br>Minus → rechts nach <b>unten</b> ↘</div>
<div class="box key"><b>Frage 2: Hochzahl gerade oder ungerade?</b><br>Das sagt dir, was <b>links</b> passiert.<br>gerade (2, 4, 6) → links <b>genauso</b> wie rechts<br>ungerade (1, 3, 5) → links <b>andersherum</b></div>
</div>
<h2 class="poly">Beispiel</h2>
<div class="cols" style="grid-template-columns:1fr 150px;align-items:center"><div class="box ex">{f('f(x) = 2x³ − 4x + 1')}
{schritte('Höchste Hochzahl suchen: ' + f('2x³'), 'Davor steht <b>+2</b> → rechts nach oben', 'Die 3 ist <b>ungerade</b> → links andersherum, also nach unten', '<b>links unten → rechts oben</b>')}</div>
<div class="center">{bild(lambda x: 2*x**3-4*x+1, u=17)}</div></div>
<h2 class="poly">Alle vier Fälle</h2>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;text-align:center">
<div>{f('x²')}<br>{bild(lambda x: x*x-1)}<br>links oben<br>rechts oben</div><div>{f('−x²')}<br>{bild(lambda x: -x*x+1)}<br>links unten<br>rechts unten</div>
<div>{f('x³')}<br>{bild(lambda x: x**3/2)}<br>links unten<br>rechts oben</div><div>{f('−x³')}<br>{bild(lambda x: -x**3/2)}<br>links oben<br>rechts unten</div></div>
<div class="box warn"><b>Falle:</b> Die höchste Hochzahl steht nicht immer vorne! Bei {f('4x² − 3x⁵')} zählt {f('−3x⁵')}.</div>
<div class="box"><b>So schreibt man das:</b> {f('x → +∞')} heißt „ganz weit nach rechts“, {f('x → −∞')} heißt „ganz weit nach links“.
{f('f(x) → +∞')} heißt „nach oben“, {f('f(x) → −∞')} heißt „nach unten“.</div>
""", f"Wie verläuft {f('f(x) = −x⁴ + 2x')}?", "Minus → rechts unten, 4 ist gerade → links genauso: links unten → rechts unten.")

lern += lernblatt(2, 'Symmetrie', 'poly', f"""
<h2 class="poly">Worum geht es?</h2>
<div class="cols">
<div class="box center"><b>Achsensymmetrisch zur y-Achse</b><br>{bild(lambda x: 0.25*x**4-2*x*x+1, u=17)}<br>Wie ein Schmetterling: Klappst du an der y-Achse, passt es genau.</div>
<div class="box center"><b>Punktsymmetrisch zum Ursprung</b><br>{bild(lambda x: 0.25*x**3-2*x, u=17)}<br>Drehst du das Blatt auf den Kopf, sieht es genauso aus.</div></div>
<h2 class="poly">Du musst nur die Hochzahlen anschauen</h2>
<table><tr><th>Hochzahlen</th><th>Symmetrie</th><th>Beispiel</th></tr>
<tr><td><b>alle gerade</b> (0, 2, 4, 6)</td><td>achsensymmetrisch zur y-Achse</td><td>{f('x⁴ − 2x²')}</td></tr>
<tr><td><b>alle ungerade</b> (1, 3, 5)</td><td>punktsymmetrisch zum Ursprung</td><td>{f('x³ − 5x')}</td></tr>
<tr><td><b>gemischt</b></td><td>keine Symmetrie</td><td>{f('x³ + x²')}</td></tr></table>
<div class="box warn"><b>Zwei Fallen:</b><br>
Eine Zahl <b>ohne x</b> hat die Hochzahl <b>0</b>, und 0 ist <b>gerade</b>: {f('3 = 3x⁰')}<br>
Ein x <b>ohne Hochzahl</b> hat die Hochzahl <b>1</b>, und 1 ist <b>ungerade</b>: {f('x = x¹')}</div>
<h2 class="poly">Beispiele</h2>
<div class="cols">
<div class="box ex">{f('f(x) = x⁴ − 2x² + 5')}{schritte('Hochzahlen: 4, 2 und 0', 'alle gerade', '<b>achsensymmetrisch zur y-Achse</b>')}</div>
<div class="box ex">{f('f(x) = 2x + 3')}{schritte('Hochzahlen: 1 und 0', 'gemischt', '<b>keine Symmetrie</b>')}</div></div>
""", f"Welche Symmetrie hat {f('f(x) = x³ + x')}?", "Hochzahlen 3 und 1, alle ungerade: punktsymmetrisch zum Ursprung.")

lern += lernblatt(3, 'Nullstellen & y-Achsenabschnitt', 'quad', f"""
<h2 class="quad">y-Achsenabschnitt: die Zahl ohne x</h2>
{f('f(x) = x² + 3x − 2')} → Der Graph trifft die y-Achse bei <b>(0 | −2)</b>. Steht keine Zahl da, ist es (0 | 0).
<h2 class="quad">Nullstellen: Wo trifft der Graph die x-Achse?</h2>
Setze die Funktion <b>gleich 0</b>. Dann schau, wie die Gleichung aussieht:
<div class="cols" style="margin-top:4px">
<div class="box ex"><b>A) Es stehen Klammern da</b><br>{f('(x − 3)(x + 2) = 0')}<br>Mal gibt nur 0, wenn ein Teil 0 ist.<br>Trick: <b>Vorzeichen umdrehen</b><br>→ <b>x = 3</b> und <b>x = −2</b><br><span class="small">Das heißt „Satz vom Nullprodukt“.</span></div>
<div class="box ex"><b>B) Überall steckt ein x</b><br>{f('x² − 5x = 0')}<br>Zieh ein x nach vorne: {f('x·(x − 5) = 0')}<br>→ <b>x = 0</b> und <b>x = 5</b><br><span class="small">Die 0 nicht vergessen!</span></div></div>
<div class="box ex"><b>C) Nur x² und eine Zahl:</b> {f('x² − 9 = 0')} &nbsp;→&nbsp; {f('x² = 9')} &nbsp;→&nbsp; <b>x = 3</b> und <b>x = −3</b> &nbsp;<span class="small">(auch (−3)·(−3) ist 9)</span></div>
<div class="box ex"><b>D) Alles da → pq-Formel</b> &nbsp; {f('x² − 6x + 5 = 0')}
{schritte('<b>p und q ablesen</b> (mit Vorzeichen): p = −6, q = 5',
          'p halbieren und Vorzeichen umdrehen: <b>3</b>',
          'Diese Zahl hoch 2, dann minus q: ' + f('3² − 5 = 4') + ' &nbsp;(das ist D)',
          'Wurzel ziehen: ' + f(rt('4') + ' = 2'),
          'Einmal plus, einmal minus: 3 + 2 = <b>5</b> und 3 − 2 = <b>1</b>')}</div>
<div class="box key">{f(f'x² + px + q = 0')} &nbsp;⇒&nbsp; {f(f"x = −{fr('p', 2)} ± √(({fr('p', 2)})² − q)")}</div>
<div class="box warn"><b>Achtung:</b> Ist D negativ, gibt es <b>keine</b> Nullstelle. Steht vor x² eine Zahl, teile zuerst alles durch diese Zahl.</div>
""", f"Löse {f('(x − 1)(x + 4) = 0')}.", "x = 1 und x = −4")

lern += lernblatt(4, 'Linearfaktordarstellung', 'quad', f"""
<h2 class="quad">Worum geht es?</h2>
Man schreibt die Funktion so, dass man die <b>Nullstellen sofort sieht</b>:
<div class="box key center"><span class="f big">f(x) = a·(x − x₁)·(x − x₂)</span><br>x₁ und x₂ sind die Nullstellen. a ist die Zahl, die vor x² steht.</div>
<h2 class="quad">Der wichtigste Trick: Vorzeichen umdrehen</h2>
<table><tr><th>Nullstelle</th><th>wird zu</th></tr><tr><td>3</td><td>{f('(x − 3)')}</td></tr><tr><td>−2</td><td>{f('(x + 2)')}</td></tr><tr><td>0</td><td>{f('x')} &nbsp;(ohne Klammer)</td></tr></table>
<div class="cols" style="grid-template-columns:1fr 190px;align-items:center;margin-top:6px">
<div class="box ex"><b>Ablesen:</b> {f('f(x) = 2(x − 3)(x + 1)')}<br>a = <b>2</b> &nbsp;<span class="small">(das ist keine Nullstelle!)</span><br>Nullstellen: <b>3</b> und <b>−1</b></div>
<div class="center">{plot(-3, 5, -5, 3, u=17, funcs=[(lambda x: 0.999*(x-3)*(x+1), ROT, '', None)], points=[(3, 0, '3', BLAU), (-1, 0, '−1', BLAU)])}<br><span class="small">{f('(x − 3)(x + 1)')}</span></div></div>
<h2 class="quad">In Klammern zerlegen</h2>
<div class="box ex">{f('f(x) = x² − 6x + 5')}
{schritte('Gleich 0 setzen: ' + f('x² − 6x + 5 = 0'), 'Nullstellen ausrechnen (pq-Formel): 3 ± 2 → <b>5 und 1</b>', 'Vorzeichen umdrehen und in Klammern schreiben: <b>' + f('f(x) = (x − 5)(x − 1)') + '</b>')}</div>
<div class="box ex">{f('f(x) = 2x² − 8')} &nbsp;<b>Hier steht eine 2 vor x². Sie kommt am Ende wieder davor.</b>
{schritte('Durch 2 teilen: ' + f('x² − 4 = 0'), 'Nullstellen: 2 und −2', '<b>' + f('f(x) = 2(x − 2)(x + 2)') + '</b>')}</div>
""", "Die Nullstellen sind 4 und −7, a = 1. Wie heißt die Funktion?", "f(x) = (x − 4)(x + 7)")

lern += lernblatt(5, 'Gegenseitige Lage', 'quad', f"""
<h2 class="quad">Worum geht es?</h2>
Wo treffen sich zwei Graphen? Am Schnittpunkt haben beide <b>denselben y-Wert</b>. Deshalb setzt man die Funktionen <b>gleich</b>.
<h2 class="quad">So geht's</h2>
<div class="cols" style="grid-template-columns:1fr 215px;align-items:center">
<div class="box ex">{f('f(x) = x² − 2x − 3')} &nbsp;und&nbsp; {f('g(x) = x + 1')}
{schritte('<b>Gleichsetzen:</b><br>' + f('x² − 2x − 3 = x + 1'),
          '<b>Alles nach links holen.</b> Dabei Vorzeichen umdrehen: aus + x wird − x, aus + 1 wird − 1<br>' + f('x² − 3x − 4 = 0'),
          '<b>x ausrechnen</b> (pq-Formel):<br>' + f('1,5 ± 2,5') + ' → x = 4 und x = −1',
          '<b>y ausrechnen:</b> x in die einfachere Funktion einsetzen<br>g(4) = 4 + 1 = 5 &nbsp;und&nbsp; g(−1) = −1 + 1 = 0',
          '<b>Punkte aufschreiben:</b> S₁(4 | 5) und S₂(−1 | 0)')}</div>
<div class="center">{plot(-3, 6, -5, 7, u=21, funcs=[(lambda x: x*x-2*x-3, ROT, 'f', (-2.7, 5.5)), (lambda x: x+1, BLAU, 'g', (5.1, 5.2))], points=[(4, 5, '', '#222'), (-1, 0, '', '#222')])}</div></div>
<h2 class="quad">Wie oft treffen sie sich?</h2>
Schau bei der pq-Formel auf die Zahl <b>unter der Wurzel</b>. Sie heißt <b>D</b>.
<table style="margin-top:4px"><tr><th class="center">D ist größer als 0</th><th class="center">D ist genau 0</th><th class="center">D ist kleiner als 0</th></tr>
<tr>{''.join(f'<td class="center">{plot(-3, 3, -2, 5, u=14, labels=False, funcs=[(lambda x: x*x, ROT, "", None), (g, BLAU, "", None)])}</td>' for g in (lambda x: x+2, lambda x: 2*x-1, lambda x: x-2))}</tr>
<tr><td class="center"><b>2 Schnittpunkte</b></td><td class="center"><b>1 Berührpunkt</b></td><td class="center"><b>kein</b> gemeinsamer Punkt</td></tr></table>
<div class="box warn"><b>Vergiss nicht die y-Werte!</b> Ein Punkt besteht immer aus x <b>und</b> y.</div>
""", f"Die Graphen treffen sich bei x = 2 und {f('g(x) = 3x − 1')}. Wie heißt der Punkt?", "g(2) = 5, also S(2 | 5)")


# ============================================================== ARBEITSBLÄTTER
def muster(t):
    return f'<div class="box ex" style="margin-left:-22px"><b>So geht\'s:</b> {t}</div>'


def zeile(*teile, cls='cols3'):
    return f'<div class="{cls}" style="margin-top:5px;row-gap:11px">' + ''.join(f'<div>{"abcdefgh"[i]}) {t}</div>' for i, t in enumerate(teile)) + '</div>'


g1 = [(lambda x: -0.5*x*x+2, 'A'), (lambda x: 0.25*x**3-2*x, 'B'), (lambda x: 0.25*x**4-2*x*x+1, 'C'), (lambda x: -0.25*x**3+2*x, 'D')]
l1 = blatt(1, 'Globaler Verlauf (leicht)', muster(f"{f('2x³ − 4x + 1')} → wichtigster Teil {f('2x³')} → Plus: rechts oben → 3 ungerade: links andersherum, also unten") + f"""
<li><b>Der wichtigste Teil.</b> Kreise den Teil mit der höchsten Hochzahl ein (mit Vorzeichen).
{zeile(*[f(t) for t in ('x⁴ − 3x²', '5x − 2x³', '7 + x²', '−x⁵ + x⁴', '3x² − x⁶ + 1', '4x + 9')])}</li>
<li><b>Schritt für Schritt.</b> Fülle die Tabelle aus.
{tab(['Funktion', 'höchste Hochzahl', 'Plus oder Minus davor?', 'rechts (oben/unten)', 'gerade oder ungerade?', 'links (oben/unten)'], ['f(x) = x² + 3', 'f(x) = −x³ + x', 'f(x) = −2x⁴ + x', 'f(x) = 5x³ − 2', 'f(x) = 6 − x²'], 5, 24)}</li>
<li><b>Graphen lesen.</b> Streiche jeweils das falsche Wort durch.
<div class="cols4" style="margin-top:5px">{''.join(f'<div class="center"><b>{n}</b><br>{plot(-4, 4, -4, 4, u=18, funcs=[(g, LILA, "", None)])}<br>Hochzahl:<br>gerade / ungerade<br>davor:<br>Plus / Minus</div>' for g, n in g1)}</div></li>
<li><b>Übersetzen.</b> Schreibe dahinter: <i>nach oben, nach unten, ganz weit rechts, ganz weit links</i>.
<div class="cols" style="margin-top:8px;row-gap:12px"><div>{f('x → +∞')} &nbsp;{__}{__}</div><div>{f('x → −∞')} &nbsp;{__}{__}</div><div>{f('f(x) → +∞')} &nbsp;{__}{__}</div><div>{f('f(x) → −∞')} &nbsp;{__}{__}</div></div></li>""")

ha, hp = (lambda x: 0.5*x*x-2), (lambda x: 0.25*x**3-2*x)
g2 = [(lambda x: 0.25*x**4-2*x*x+1, 'A'), (lambda x: -0.25*x**3+2*x, 'B'), (lambda x: 0.5*(x-2)**2-2, 'C')]
l2 = blatt(2, 'Symmetrie (leicht)', muster(f"{f('x⁴ − 2x² + 5')} → Hochzahlen 4, 2, 0 → alle gerade → achsensymmetrisch zur y-Achse") + f"""
<li><b>Hochzahlen aufschreiben.</b> Denk daran: Zahl ohne x → 0, x ohne Hochzahl → 1.
{tab(['Funktion', 'Hochzahlen', 'gerade, ungerade oder gemischt?', 'Symmetrie (Achse / Punkt / keine)'], ['f(x) = x⁴ + x²', 'f(x) = x³ + x', 'f(x) = x² + 5', 'f(x) = x³ + x²', 'f(x) = 4x', 'f(x) = 6'], 3, 26)}</li>
<li><b>Graphen lesen.</b> Achsensymmetrisch, punktsymmetrisch oder keine Symmetrie?
<div class="cols3" style="margin-top:5px">{''.join(f'<div class="center"><b>{n}</b><br>{plot(-4, 4, -4, 4, u=18, funcs=[(g, LILA, "", None)])}<br><br>{__}{__}</div>' for g, n in g2)}</div></li>
<li><b>Graph ergänzen.</b> Zeichne die linke Hälfte.
<div class="cols" style="margin-top:4px"><div class="center">a) achsensymmetrisch (spiegeln)<br>{bild(ha, u=19, bereich=(0, 4))}</div><div class="center">b) punktsymmetrisch (auf den Kopf drehen)<br>{bild(hp, u=19, bereich=(0, 4))}</div></div></li>
<li><b>Störenfried.</b> Ein Teil macht die Symmetrie kaputt. Streiche ihn durch.
{zeile(*[f(t) for t in ('x⁴ + x² + x', 'x³ + x + 2', 'x⁵ − x² + x³')])}</li>""")

l3 = blatt(3, 'Nullstellen (leicht)', f"""
<li><b>y-Achsenabschnitt.</b> Wo trifft der Graph die y-Achse? <span class="small">(Zahl ohne x)</span>
{zeile(*[f(t) + f'<br>(0 | {_})' for t in ('x² + 3x − 2', 'x² − 5x + 4', '2x² + 7', 'x² − 3x')], cls='cols4')}</li>
<li><b>Klammern.</b> Lies die Lösungen ab. <span class="small">(Vorzeichen umdrehen)</span>
{zeile(*[f(t) + f'<br>x = {_} , x = {_}' for t in ('(x − 2)(x − 5) = 0', '(x + 1)(x − 4) = 0', 'x(x − 3) = 0', '(x + 6)(x + 2) = 0')], cls='cols4')}</li>
<li><b>x ausklammern.</b> Fülle die Lücken.
<div style="margin-top:5px;line-height:2">a) {f('x² − 4x = 0')} &nbsp;→&nbsp; {f('x·(x −')} {_} {f(') = 0')} &nbsp;→&nbsp; x = {_} , x = {_}<br>
b) {f('x² + 5x = 0')} &nbsp;→&nbsp; {f('x·(x +')} {_} {f(') = 0')} &nbsp;→&nbsp; x = {_} , x = {_}<br>
c) {f('x² − 8x = 0')} &nbsp;→&nbsp; {__} {f('= 0')} &nbsp;→&nbsp; x = {_} , x = {_}</div></li>
<li><b>Nur x² und eine Zahl.</b> Es gibt immer zwei Lösungen.
{zeile(*[f(t) + f'<br>x = {_} , x = {_}' for t in ('x² = 25', 'x² = 1', 'x² − 36 = 0', 'x² − 49 = 0')], cls='cols4')}</li>
<li><b>pq-Formel in Schritten.</b> Die erste Zeile ist ein Beispiel.
<table class="w" style="margin-top:5px"><tr><th style="width:26%">Gleichung</th><th>p</th><th>q</th><th>p halb, Vorzeichen umdrehen</th><th>hoch 2, minus q (= D)</th><th>Wurzel</th><th>plus</th><th>minus</th></tr>
<tr style="background:#eef5fb"><td>{f('x² − 6x + 5 = 0')}</td><td>−6</td><td>5</td><td>3</td><td>9 − 5 = 4</td><td>2</td><td class="nb">x = 5</td><td class="nb">x = 1</td></tr>
{''.join(f'<tr style="height:36px"><td>{"abcd"[i]}) {f(t)}</td>{"<td></td>" * 7}</tr>' for i, t in enumerate(('x² − 4x + 3 = 0', 'x² − 6x + 8 = 0', 'x² + 2x − 8 = 0', 'x² + 8x + 12 = 0')))}</table>
<span class="small">Tipp zu c): minus eine negative Zahl wird plus, also 1 − (−8) = 1 + 8.</span></li>""")


def zerlegen(t):
    return (f'<tr style="height:44px"><td>{f(t)}</td><td>p = {_} , q = {_}</td><td>x = {_} ± {_}</td>'
            f'<td>{_} und {_}</td><td>{f("(x")} {_}{f(")(x")} {_}{f(")")}</td></tr>')


l4 = blatt(4, 'Linearfaktoren (leicht)', muster(f"Nullstellen 5 und −1 → Vorzeichen umdrehen → {f('(x − 5)(x + 1)')}") + f"""
<li><b>Von der Nullstelle zur Klammer.</b>
{zeile(*[f'{n} → {__}' for n in ('3', '−2', '7', '−5', '0', '1')])}</li>
<li><b>Funktion aufschreiben.</b> a ist immer 1.
{zeile(*[f'Nullstellen {n}<br>f(x) = {__}{__}' for n in ('2 und 6', '−1 und 4', '−3 und −2', '0 und 5')], cls='cols')}</li>
<li><b>Ablesen.</b> a ist die Zahl ganz vorne.
{tab(['Funktion', 'a', 'Nullstelle x₁', 'Nullstelle x₂'], ['f(x) = 3(x − 1)(x − 2)', 'f(x) = −2(x + 4)(x − 1)', 'f(x) = 5x(x − 6)'], 3, 38)}</li>
<li><b>Aus dem Graphen.</b> Lies die Nullstellen ab und schreibe die Funktion auf. a ist 1.
<div class="cols" style="margin-top:5px"><div class="center">{plot(-5, 5, -5, 4, u=16, funcs=[(lambda x: (x+3)*(x-1), ROT, '', None)])}<br>a) f(x) = {__}{__}</div>
<div class="center">{plot(-5, 5, -5, 4, u=16, funcs=[(lambda x: (x-1)*(x-4), ROT, '', None)])}<br>b) f(x) = {__}{__}</div></div></li>
<li><b>Zerlegen mit der pq-Formel.</b>
<table style="margin-top:5px"><tr><th>Funktion</th><th>p und q</th><th>pq-Formel</th><th>Nullstellen</th><th>in Klammern</th></tr>
{''.join(zerlegen(t) for t in ('x² − 8x + 15', 'x² + 4x − 5', 'x² − 10x + 9'))}</table></li>""")


def rechnung(nr, fx, gx):
    return f"""<div class="box kurz" style="line-height:2.05;white-space:nowrap"><b>{nr})</b> {f('f(x) = ' + fx)} &nbsp;und&nbsp; {f('g(x) = ' + gx)}<br>
1. Gleich: {__} = {__}<br>2. Alles links: {f('x²')} {__} = 0<br>3. pq-Formel: x = {_} ± {_}<br>
&nbsp;&nbsp;&nbsp; → x₁ = {_} , x₂ = {_}<br>4. y-Werte: g({_}) = {_} , g({_}) = {_}<br>5. Punkte: S₁( {_} | {_} ) , S₂( {_} | {_} )</div>"""


l5 = blatt(5, 'Gegenseitige Lage (leicht)', f"""
<li><b>Schnittpunkte ablesen.</b> Erst x (links/rechts), dann y (hoch/runter).
<div class="cols" style="margin-top:5px"><div class="center">{plot(-4, 5, -2, 6, u=18, funcs=[(lambda x: x*x-1, ROT, '', None), (lambda x: x+1, BLAU, '', None)])}<br>a) S₁( {_} | {_} ) , S₂( {_} | {_} )</div>
<div class="center">{plot(-3, 6, -2, 6, u=18, funcs=[(lambda x: x*x-4*x+3, ROT, '', None), (lambda x: 3-x, BLAU, '', None)])}<br>b) S₁( {_} | {_} ) , S₂( {_} | {_} )</div></div></li>
<li><b>Alles auf eine Seite.</b> Beim Rüberholen dreht sich das Vorzeichen um. <br>Beispiel: {f('x² = 5x − 4')} &nbsp;→&nbsp; {f('x² − 5x + 4 = 0')}
<div style="line-height:2;margin-top:4px">a) {f('x² = 2x + 3')} &nbsp;→&nbsp; {f('x²')} {__}{__} = 0<br>b) {f('x² + 1 = 4x − 2')} &nbsp;→&nbsp; {f('x²')} {__}{__} = 0<br>c) {f('x² + 3x = x + 8')} &nbsp;→&nbsp; {f('x²')} {__}{__} = 0</div></li>
<li><b>Wie viele gemeinsame Punkte?</b> Schreibe 2, 1 oder 0.
{zeile(*[f'D = {d} → {_}' for d in ('4', '0', '−3', '9')], cls='cols4')}</li>
<li><b>Jetzt alles zusammen.</b> Fülle die Lücken.
<div class="cols" style="margin-top:4px">{rechnung('a', 'x² − 2x', '2x − 3')}{rechnung('b', 'x² + x − 1', '3x + 2')}</div>
Probe: Setze ein x auch in f ein. Kommt dasselbe y heraus?{sp(2)}</li>""")

# ==================================================================== LÖSUNGEN
loes = EXTRA + f"""<style>body {{ font-size: 10.6pt; line-height: 1.36; }} .f {{ font-size: 12pt; }}</style>
<div class="page"><h1>Lösungen – leicht <small>Erst selbst rechnen, dann vergleichen!</small></h1>
<h2 class="poly">Blatt 1 · Globaler Verlauf</h2><div class="cols sol"><div>
<p><b>1)</b> a) x⁴ &nbsp; b) −2x³ &nbsp; c) x² &nbsp; d) −x⁵ &nbsp; e) −x⁶ &nbsp; f) 4x</p>
<p><b>3)</b> A: gerade, Minus &nbsp; B: ungerade, Plus<br>C: gerade, Plus &nbsp; D: ungerade, Minus</p>
<p><b>4)</b> x → +∞: ganz weit rechts &nbsp; x → −∞: ganz weit links<br>f(x) → +∞: nach oben &nbsp; f(x) → −∞: nach unten</p></div><div>
<p><b>2)</b> a) 2, Plus, rechts oben, gerade, links oben<br>b) 3, Minus, rechts unten, ungerade, links oben<br>c) 4, Minus, rechts unten, gerade, links unten<br>d) 3, Plus, rechts oben, ungerade, links unten<br>e) 2, Minus, rechts unten, gerade, links unten</p></div></div>
<h2 class="poly">Blatt 2 · Symmetrie</h2><div class="cols sol"><div>
<p><b>1)</b> a) 4, 2 → gerade → Achse<br>b) 3, 1 → ungerade → Punkt<br>c) 2, 0 → gerade → Achse<br>d) 3, 2 → gemischt → keine<br>e) 1 → ungerade → Punkt<br>f) 0 → gerade → Achse</p>
<p><b>2)</b> A achsensymmetrisch, B punktsymmetrisch, C keine<br><span class="small">(C ist zwar in sich gespiegelt, aber nicht an der y-Achse.)</span></p></div><div>
<p><b>3)</b></p><div class="cols"><div>{bild(ha, u=13)}</div><div>{bild(hp, u=13)}</div></div>
<p style="margin-top:5px"><b>4)</b> a) x weg (Rest gerade) &nbsp; b) 2 weg (Rest ungerade)<br>c) −x² weg (Rest ungerade)</p></div></div>
<h2 class="quad">Blatt 3 · Nullstellen</h2><div class="cols sol"><div>
<p><b>1)</b> a) (0|−2) &nbsp; b) (0|4) &nbsp; c) (0|7) &nbsp; d) (0|0)</p>
<p><b>2)</b> a) 2; 5 &nbsp; b) −1; 4 &nbsp; c) 0; 3 &nbsp; d) −6; −2</p>
<p><b>3)</b> a) x·(x − 4) → 0; 4 &nbsp; b) x·(x + 5) → 0; −5<br>c) x·(x − 8) → 0; 8</p>
<p><b>4)</b> a) 5; −5 &nbsp; b) 1; −1 &nbsp; c) 6; −6 &nbsp; d) 7; −7</p></div><div>
<p><b>5)</b> (p / q / p halb umgedreht / D / Wurzel)<br>a) −4 / 3 / 2 / 4 − 3 = 1 / 1 → <b>x = 3; 1</b><br>b) −6 / 8 / 3 / 9 − 8 = 1 / 1 → <b>x = 4; 2</b><br>
c) 2 / −8 / −1 / 1 + 8 = 9 / 3 → <b>x = 2; −4</b><br>d) 8 / 12 / −4 / 16 − 12 = 4 / 2 → <b>x = −2; −6</b></p></div></div></div>
<div class="page"><h2 class="quad" style="margin-top:0">Blatt 4 · Linearfaktoren</h2><div class="cols sol"><div>
<p><b>1)</b> a) (x − 3) &nbsp; b) (x + 2) &nbsp; c) (x − 7) &nbsp; d) (x + 5) &nbsp; e) x &nbsp; f) (x − 1)</p>
<p><b>2)</b> a) (x − 2)(x − 6) &nbsp; b) (x + 1)(x − 4)<br>c) (x + 3)(x + 2) &nbsp; d) x(x − 5)</p>
<p><b>3)</b> a) a = 3; 1 und 2 &nbsp; b) a = −2; −4 und 1<br>c) a = 5; 0 und 6</p></div><div>
<p><b>4)</b> a) Nullstellen −3; 1 → (x + 3)(x − 1)<br>b) Nullstellen 1; 4 → (x − 1)(x − 4)</p>
<p><b>5)</b> p = −8, q = 15: 4 ± 1 → 5; 3 → <b>(x − 5)(x − 3)</b><br>p = 4, q = −5: −2 ± 3 → 1; −5 → <b>(x − 1)(x + 5)</b><br>p = −10, q = 9: 5 ± 4 → 9; 1 → <b>(x − 9)(x − 1)</b></p></div></div>
<h2 class="quad">Blatt 5 · Gegenseitige Lage</h2><div class="cols sol"><div>
<p><b>1)</b> a) S₁(−1|0), S₂(2|3) &nbsp; b) S₁(0|3), S₂(3|0)</p>
<p><b>2)</b> a) x² − 2x − 3 = 0<br>b) x² − 4x + 3 = 0<br>c) x² + 2x − 8 = 0</p>
<p><b>3)</b> a) 2 &nbsp; b) 1 &nbsp; c) 0 &nbsp; d) 2</p></div><div>
<p><b>4)</b> a) x² − 2x = 2x − 3 → x² − 4x + 3 = 0<br>x = 2 ± 1 → 3; 1 &nbsp; g(3) = 3, g(1) = −1<br><b>S₁(3|3), S₂(1|−1)</b><br>Probe: f(3) = 9 − 6 = 3 ✓</p>
<p>b) x² + x − 1 = 3x + 2 → x² − 2x − 3 = 0<br>x = 1 ± 2 → 3; −1 &nbsp; g(3) = 11, g(−1) = −1<br><b>S₁(3|11), S₂(−1|−1)</b><br>Probe: f(3) = 9 + 3 − 1 = 11 ✓</p></div></div></div>"""

files = {
    'Lernblaetter_leicht.html': doc('Lernblätter leicht', lern),
    'Arbeitsblaetter_leicht.html': doc('Arbeitsblätter leicht', EXTRA + l1 + l2 + l3 + l4 + l5),
    'Arbeitsblaetter_leicht_Loesungen.html': doc('Lösungen zu den leichten Arbeitsblättern', loes),
}
if __name__ == '__main__':
    for name, html in files.items():
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
            fh.write(html)
    print('ok')
