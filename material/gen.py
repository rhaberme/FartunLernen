#!/usr/bin/env python3
"""Erzeugt Lernblätter, Arbeitsblätter und Lösungen als HTML (danach -> PDF).

Themen: Polynomfunktionen (globaler Verlauf, Symmetrie) und quadratische Funktionen
(y-Achsenabschnitt, Nullstellen, Linearfaktordarstellung, gegenseitige Lage).
"""
import itertools
import os

OUT = os.path.dirname(os.path.abspath(__file__))
BLAU, ROT, GRUEN, LILA = '#1f6fb2', '#b5482f', '#2e8a57', '#7a3fa8'
_clip = itertools.count()


def plot(xmin, xmax, ymin, ymax, funcs=(), points=(), u=20, labels=True):
    """funcs: (fn, farbe, name, (x, y) der Beschriftung[, (von, bis)]); points: (x, y, name, farbe)"""
    w, h = (xmax - xmin) * u, (ymax - ymin) * u
    X = lambda x: (x - xmin) * u
    Y = lambda y: (ymax - y) * u
    cid = f'clip{next(_clip)}'
    s = [f'<svg class="plot" width="{w+2}" height="{h+2}" viewBox="-1 -1 {w+2} {h+2}" xmlns="http://www.w3.org/2000/svg">']
    for i in range(xmin, xmax + 1):
        s.append(f'<line x1="{X(i)}" y1="0" x2="{X(i)}" y2="{h}" stroke="#cfd8e3" stroke-width="0.7"/>')
    for j in range(ymin, ymax + 1):
        s.append(f'<line x1="0" y1="{Y(j)}" x2="{w}" y2="{Y(j)}" stroke="#cfd8e3" stroke-width="0.7"/>')
    s.append(f'<line x1="0" y1="{Y(0)}" x2="{w}" y2="{Y(0)}" stroke="#222" stroke-width="1.3"/>')
    s.append(f'<line x1="{X(0)}" y1="0" x2="{X(0)}" y2="{h}" stroke="#222" stroke-width="1.3"/>')
    s.append(f'<polygon points="{w},{Y(0)} {w-7},{Y(0)-4} {w-7},{Y(0)+4}" fill="#222"/>')
    s.append(f'<polygon points="{X(0)},0 {X(0)-4},7 {X(0)+4},7" fill="#222"/>')
    if labels:
        s.append(f'<text x="{w-9}" y="{Y(0)-7}" font-size="11" font-style="italic">x</text>')
        s.append(f'<text x="{X(0)+7}" y="10" font-size="11" font-style="italic">y</text>')
        for i in range(xmin + 1, xmax):
            if i:
                s.append(f'<text x="{X(i)}" y="{Y(0)+10}" font-size="8" text-anchor="middle" fill="#555">{i}</text>')
        for j in range(ymin + 1, ymax):
            if j:
                s.append(f'<text x="{X(0)-3}" y="{Y(j)+3}" font-size="8" text-anchor="end" fill="#555">{j}</text>')
    s.append(f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{h}"/></clipPath></defs>')
    for fn, farbe, name, pos, *bereich in funcs:
        a, b = bereich[0] if bereich else (xmin, xmax)
        pts = []
        for k in range(401):
            x = a + (b - a) * k / 400
            y = max(ymin - 40, min(ymax + 40, fn(x)))
            pts.append(f'{X(x):.1f},{Y(y):.1f}')
        s.append(f'<polyline clip-path="url(#{cid})" points="{" ".join(pts)}" fill="none" stroke="{farbe}" stroke-width="2.1"/>')
        if name:
            s.append(f'<text x="{X(pos[0])}" y="{Y(pos[1])}" font-size="13" font-weight="bold" fill="{farbe}" '
                     f'stroke="#fff" stroke-width="3" paint-order="stroke">{name}</text>')
    for px, py, name, farbe in points:
        s.append(f'<circle cx="{X(px)}" cy="{Y(py)}" r="3.2" fill="{farbe}"/>')
        if name:
            s.append(f'<text x="{X(px)+6}" y="{Y(py)-5}" font-size="10.5" font-weight="bold" fill="{farbe}" '
                     f'stroke="#fff" stroke-width="3" paint-order="stroke">{name}</text>')
    s.append('</svg>')
    return ''.join(s)


CSS = """
@page { size: A4; margin: 13mm 14mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10.4pt; line-height: 1.36; color: #1d2430; margin: 0; }
h1 { font-size: 18pt; margin: 0; color: #123b6d; }
h1 small { font-size: 10pt; color: #6b7686; font-weight: normal; display: block; margin-top: 2px; }
h2 { font-size: 12.5pt; margin: 11px 0 5px; padding: 4px 9px; border-radius: 5px; color: #fff; break-after: avoid; }
h3 { font-size: 11pt; margin: 9px 0 3px; color: #123b6d; break-after: avoid; }
h2.poly { background: #7a3fa8; }
h2.quad { background: #b5482f; }
.page { page-break-after: always; }
.page:last-child { page-break-after: auto; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 16px; }
.cols3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px 14px; }
.cols4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px 12px; }
.box { border: 1.5px solid #c9d3df; border-radius: 7px; padding: 6px 10px; margin: 5px 0; break-inside: avoid; }
.key { background: #fff7d6; border-color: #e9c84a; }
.warn { background: #fdecea; border-color: #e8a29a; }
.ex { background: #eef5fb; border-color: #a9c7e3; }
.f { font-family: "Cambria Math", "STIX Two Math", "Times New Roman", serif; font-size: 12pt; white-space: nowrap; }
.big { font-size: 14pt; }
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 0.88em; margin: 0 2px; line-height: 1.15; }
.frac > span:first-child { border-bottom: 1px solid currentColor; padding: 0 2px; }
.rt { display: inline-block; line-height: 1.1; border-top: 1px solid currentColor; padding: 0 2px; }
.nb { white-space: nowrap; }
table { border-collapse: collapse; width: calc(100% - 1px); break-inside: avoid; }
td, th { border: 1px solid #c9d3df; padding: 4px 7px; text-align: left; }
th { background: #eef2f6; }
ol.tasks { padding-left: 22px; margin: 8px 0; }
ol.tasks > li { margin-bottom: 13px; break-inside: avoid; }
.head { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #123b6d; padding-bottom: 4px; margin-bottom: 8px; }
.name { font-size: 9.5pt; color: #555; white-space: nowrap; }
.space { border-bottom: 1px dotted #999; height: 25px; }
.center { text-align: center; }
.small { font-size: 9pt; color: #555; }
.sol p { margin: 0 0 6px; break-inside: avoid; }
ul { margin: 2px 0; padding-left: 18px; }
"""


def doc(title, body):
    return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}</style></head><body>{body}</body></html>')


def fr(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'


def rt(a):
    return f'√<span class="rt">{a}</span>'


def f(t):
    return f'<span class="f">{t}</span>'


def sp(n):
    return '<div class="space"></div>' * n


def teile(cls, *terme):
    """Teilaufgaben a), b), c) ... nebeneinander."""
    return f'<div class="{cls}">' + ''.join(f'<div>{"abcdefghijkl"[i]}) {f(t)}</div>' for i, t in enumerate(terme)) + '</div>'


def blatt(nr, titel, inhalt):
    return (f'<div class="page"><div class="head"><h1>Blatt {nr} · {titel}</h1>'
            f'<div class="name">Name: __________________ &nbsp; Datum: _________</div></div>'
            f'<ol class="tasks">{inhalt}</ol></div>')


# ================================================================ LERNBLÄTTER
def mini(fn):
    return plot(-3, 3, -3, 3, u=13, labels=False, funcs=[(fn, LILA, '', None)])


lern = f"""
<div class="page">
<h1>Lernblatt 1 · Polynomfunktionen <small>Globaler Verlauf · Symmetrie</small></h1>
<div class="box key">Eine <b>Polynomfunktion</b> (auch: <b>ganzrationale Funktion</b>) ist eine Summe aus Potenzen von x, z. B. {f('f(x) = 2x³ − 4x + 1')}<br>
<b>Grad</b> = höchster Exponent (hier 3) &nbsp;·&nbsp; <b>Leitkoeffizient</b> = Zahl vor der höchsten Potenz (hier 2)
&nbsp;·&nbsp; <b class="nb">y-Achsenabschnitt</b> = Zahl ohne x (hier 1)</div>

<h2 class="poly">Globaler Verlauf: Woher kommt der Graph, wohin geht er?</h2>
Es zählt <b>nur der Term mit dem höchsten Exponenten</b>. Alle anderen Terme sind für sehr große und sehr kleine x unwichtig.
Frage dich zwei Dinge: Ist der Grad <b>gerade oder ungerade</b>? Ist der Leitkoeffizient <b>positiv oder negativ</b>?
<table style="margin-top:6px">
<tr><th></th><th class="center">Grad gerade, Zahl +</th><th class="center">Grad gerade, Zahl −</th><th class="center">Grad ungerade, Zahl +</th><th class="center">Grad ungerade, Zahl −</th></tr>
<tr><th>Bild</th><td class="center">{mini(lambda x: 0.5*x**4-1.5*x*x)}</td><td class="center">{mini(lambda x: -0.5*x**4+1.5*x*x)}</td><td class="center">{mini(lambda x: 0.5*x**3-1.5*x)}</td><td class="center">{mini(lambda x: -0.5*x**3+1.5*x)}</td></tr>
<tr><th>Verlauf</th><td>links oben →<br>rechts oben</td><td>links unten →<br>rechts unten</td><td>links unten →<br>rechts oben</td><td>links oben →<br>rechts unten</td></tr>
<tr><th>x → −∞</th><td>{f('f(x) → +∞')}</td><td>{f('f(x) → −∞')}</td><td>{f('f(x) → −∞')}</td><td>{f('f(x) → +∞')}</td></tr>
<tr><th>x → +∞</th><td>{f('f(x) → +∞')}</td><td>{f('f(x) → −∞')}</td><td>{f('f(x) → +∞')}</td><td>{f('f(x) → −∞')}</td></tr>
</table>
<div class="box ex"><b>Beispiel:</b> {f('f(x) = 4x² − 3x⁵ + 1')} &nbsp;→ höchste Potenz ist {f('−3x⁵')} (steht nicht vorne!) → Grad 5 ungerade, −3 negativ
→ von links oben nach rechts unten: {f('f(x) → +∞')} für {f('x → −∞')} und {f('f(x) → −∞')} für {f('x → +∞')}.</div>

<h2 class="poly">Symmetrie: Schau nur auf die Exponenten</h2>
<div class="cols3">
<div class="box key" style="margin:0"><b>Nur gerade</b> Exponenten<br>→ <b>achsensymmetrisch</b> zur y-Achse<br><span class="small">Nachweis: f(−x) = f(x)</span></div>
<div class="box key" style="margin:0"><b>Nur ungerade</b> Exponenten<br>→ <b>punktsymmetrisch</b> zum Ursprung<br><span class="small">Nachweis: f(−x) = −f(x)</span></div>
<div class="box key" style="margin:0"><b>Gemischt</b><br>→ <b>keine</b> Symmetrie<br><span class="small">(zur y-Achse oder zum Ursprung)</span></div>
</div>
<div class="box warn"><b>Die zwei Fallen:</b> Eine Zahl ohne x hat den Exponenten 0, und <b>0 ist gerade</b>: {f('3 = 3x⁰')}.
Ein x ohne Exponent hat den Exponenten 1, also <b>ungerade</b>: {f('x = x¹')}.</div>
<table>
<tr><th>Beispiele aus deinem Heft</th><th>Exponenten</th><th>Symmetrie</th></tr>
<tr><td>{f(f'f(x) = −{fr(1,3)}x⁶ + {fr(2,7)}x² − 1')}</td><td>6, 2, 0 → alle gerade</td><td>achsensymmetrisch zur y-Achse</td></tr>
<tr><td>{f('f(x) = 10x³')}</td><td>3 → ungerade</td><td>punktsymmetrisch zum Ursprung</td></tr>
<tr><td>{f('f(x) = 2x¹ + 3x⁰')}</td><td>1, 0 → gemischt</td><td>keine</td></tr>
<tr><td>{f('f(x) = x³ + 2x⁵ + 8x⁴')}</td><td>3, 5, 4 → gemischt</td><td>keine</td></tr>
</table>
<div class="box ex"><b>Rechnerischer Nachweis:</b> −x einsetzen. Gerade Exponenten schlucken das Minus, ungerade behalten es.<br>
{f('f(x) = x³ − 5x')}: &nbsp; {f('f(−x) = (−x)³ − 5·(−x) = −x³ + 5x = −(x³ − 5x) = −f(x)')} → punktsymmetrisch</div>
</div>

<div class="page">
<h1>Lernblatt 2 · Nullstellen & y-Achsenabschnitt <small>Quadratische Funktionen</small></h1>
<h2 class="quad">y-Achsenabschnitt: x = 0 einsetzen</h2>
<div class="cols">
<div class="box key">In {f('f(x) = ax² + bx + c')} ist es einfach <b>c</b>.<br>Schnittpunkt mit der y-Achse: <b>(0 | c)</b></div>
<div class="box ex">{f('f(x) = x² − 6x + 5')} → (0 | 5)<br>{f('f(x) = 2(x − 1)(x + 3)')} <br>→ {f('2·(−1)·3 = −6')} → (0 | −6)</div>
</div>

<h2 class="quad">Nullstellen: f(x) = 0 setzen – aber welcher Weg?</h2>
<table>
<tr><th style="width:37%">So sieht die Gleichung aus</th><th style="width:27%">Beispiel</th><th>Weg</th></tr>
<tr><td>Schon ein <b>Produkt</b></td><td>{f('(x − 4)(x + 1) = 0')}</td><td>① Satz vom Nullprodukt</td></tr>
<tr><td>Es gibt <b>kein c</b> (jeder Term hat ein x)</td><td>{f('2x² + 8x = 0')}</td><td>① x ausklammern, dann Nullprodukt</td></tr>
<tr><td>Es gibt <b>kein bx</b> (nur x² und eine Zahl)</td><td>{f('2x² − 18 = 0')}</td><td>② Umformen und Wurzel ziehen</td></tr>
<tr><td><b>Alles da</b>: x², x und eine Zahl</td><td>{f('x² − 6x + 5 = 0')}</td><td>③ pq-Formel</td></tr>
</table>

<h3>① Satz vom Nullprodukt</h3>
<div class="box key">Ein Produkt ist genau dann 0, wenn <b>mindestens ein Faktor 0</b> ist. Also jeden Faktor einzeln gleich 0 setzen.</div>
<div class="cols">
<div class="box ex"><b>Schon ein Produkt</b><br>{f('(x − 4)(x + 1) = 0')}<br>{f('x − 4 = 0')} &nbsp;oder&nbsp; {f('x + 1 = 0')}<br><b>x₁ = 4, &nbsp;x₂ = −1</b></div>
<div class="box ex"><b>Erst ausklammern</b><br>{f('2x² + 8x = 0')}<br>{f('2x(x + 4) = 0')}<br><b>x₁ = 0, &nbsp;x₂ = −4</b> &nbsp;<span class="small">Die 0 nicht vergessen!</span></div>
</div>

<h3>② Umformen und Wurzel ziehen</h3>
<div class="cols">
<div class="box ex">{f('2x² − 18 = 0')} &nbsp;| + 18<br>{f('2x² = 18')} &nbsp;| : 2<br>{f('x² = 9')} &nbsp;| Wurzel, <b>±</b> nicht vergessen<br><b>x₁ = 3, &nbsp;x₂ = −3</b></div>
<div class="box ex"><b>Geht auch mit Klammer:</b><br>{f('(x − 1)² − 9 = 0')} → {f('(x − 1)² = 9')}<br>{f('x − 1 = 3')} &nbsp;oder&nbsp; {f('x − 1 = −3')}<br><b>x₁ = 4, &nbsp;x₂ = −2</b></div>
</div>
<span class="small">Steht rechts eine negative Zahl, z. B. x² = −4, gibt es keine Nullstelle.</span>

<h3>③ pq-Formel</h3>
<div class="box key">{f('x² + px + q = 0')} &nbsp;⇒&nbsp; <span class="f big">x = −{fr('p', 2)} ± √(({fr('p', 2)})² − q)</span>
&nbsp;&nbsp; Vor x² muss <b>1</b> stehen, sonst zuerst durch a teilen!</div>
<div class="cols">
<div class="box ex">{f('x² − 6x + 5 = 0')} &nbsp;→ p = −6, q = 5<br>{f(f'x = 3 ± {rt("3² − 5")} = 3 ± {rt("4")} = 3 ± 2')}<br><b>x₁ = 5, &nbsp;x₂ = 1</b></div>
<div class="box"><b>Unter der Wurzel steht die Diskriminante D</b><br>D &gt; 0 → <b>2</b> Nullstellen<br>D = 0 → <b>1</b> Nullstelle (doppelt)<br>D &lt; 0 → <b>keine</b> Nullstelle</div>
</div>

<div class="box warn"><b>Typische Fehler:</b> p und q ohne Vorzeichen abgelesen · nicht durch a geteilt · durch x geteilt statt ausgeklammert (dann fehlt x = 0) · das ± vergessen</div>
</div>

<div class="page">
<h1>Lernblatt 3 · Linearfaktoren & gegenseitige Lage <small>Quadratische Funktionen</small></h1>
<h2 class="quad">Linearfaktordarstellung (Linearfaktorzerlegung)</h2>
<div class="box key"><span class="f big">f(x) = a(x − x₁)(x − x₂)</span> &nbsp;&nbsp; x₁ und x₂ sind die Nullstellen, a ist die Zahl vor x².<br>
<b>Vorzeichen drehen sich um:</b> Nullstelle 3 → (x − 3), &nbsp; Nullstelle −1 → (x + 1), &nbsp; Nullstelle 0 → x</div>
<div class="cols">
<div class="box ex"><b>Zerlegen: {f('f(x) = 2x² − 4x − 6')}</b><br>
1. Null setzen, durch a = 2 teilen: {f('x² − 2x − 3 = 0')}<br>
2. pq-Formel: {f(f'x = 1 ± {rt("1 + 3")} = 1 ± 2')} → 3 und −1<br>
3. Einsetzen, <b>a wieder davor</b>: <b>{f('f(x) = 2(x − 3)(x + 1)')}</b><br>
<span class="small">Probe: 2(x² + x − 3x − 3) = 2x² − 4x − 6 ✓</span></div>
<div class="box"><b>Sonderfälle</b>
<ul><li>Nur eine Nullstelle: {f('x² − 10x + 25 = (x − 5)²')}</li>
<li>Keine Nullstelle: Zerlegung <b>nicht möglich</b></li>
<li>Kein c: ausklammern reicht: {f('x² + 7x = x(x + 7)')}</li>
<li>Binomische Formel: {f('x² − 16 = (x − 4)(x + 4)')}</li></ul></div>
</div>

<h2 class="quad">Gegenseitige Lage: Wo schneiden sich zwei Graphen?</h2>
<div class="cols" style="grid-template-columns:1.45fr 1fr;align-items:center">
<div>
<div class="box key"><b>Rezept</b><br>
1. <b>Gleichsetzen:</b> f(x) = g(x)<br>
2. <b>Alles auf eine Seite</b> bringen (= 0)<br>
3. <b>x ausrechnen</b> (pq-Formel, Ausklammern oder Umformen)<br>
4. <b>y ausrechnen:</b> jedes x in f oder g einsetzen<br>
5. <b>Punkte aufschreiben:</b> S(x | y)</div>
<div class="box ex"><b>Beispiel:</b> {f('f(x) = x² − 2x − 3')} und {f('g(x) = x + 1')}<br>
{f('x² − 2x − 3 = x + 1')} &nbsp;| − x − 1<br>
{f('x² − 3x − 4 = 0')}<br>
{f(f'x = 1,5 ± {rt("2,25 + 4")} = 1,5 ± 2,5')} → x₁ = 4, x₂ = −1<br>
g(4) = 5 und g(−1) = 0 → <b>S₁(4 | 5), &nbsp;S₂(−1 | 0)</b></div>
</div>
<div class="center">{plot(-3, 6, -5, 7, u=20, funcs=[(lambda x: x*x-2*x-3, ROT, 'f', (-2.6, 5.5)), (lambda x: x+1, BLAU, 'g', (5.2, 5.4))], points=[(4, 5, '', '#222'), (-1, 0, '', '#222')])}</div>
</div>

<h3>Wie viele Schnittpunkte? Die Diskriminante D (Zahl unter der Wurzel) entscheidet.</h3>
<table class="center">
<tr><th class="center">D &gt; 0</th><th class="center">D = 0</th><th class="center">D &lt; 0</th></tr>
<tr>{''.join(f'<td class="center">{plot(-3, 3, -2, 5, u=14, labels=False, funcs=[(lambda x: x*x, ROT, "", None), (g, BLAU, "", None)], points=p)}</td>' for g, p in [
    (lambda x: x+2, [(-1, 1, '', '#222'), (2, 4, '', '#222')]),
    (lambda x: 2*x-1, [(1, 1, '', '#222')]),
    (lambda x: x-2, [])])}</tr>
<tr><td class="center"><b>2 Schnittpunkte</b><br>Gerade heißt Sekante</td><td class="center"><b>1 Berührpunkt</b><br>Gerade heißt Tangente</td><td class="center"><b>kein</b> gemeinsamer Punkt<br>Gerade heißt Passante</td></tr>
</table>
<div class="box"><b>Zwei Parabeln</b> gehen genauso. Fällt x² beim Umformen weg, bleibt eine einfache Gleichung ohne x², dann brauchst du keine pq-Formel.</div>
<div class="box warn"><b>Typische Fehler:</b> y-Werte vergessen (gefragt sind <b>Punkte</b>!) · beim Rüberbringen das Vorzeichen nicht gedreht · bei −x² nicht durch −1 geteilt</div>
</div>
"""

# ============================================================== ARBEITSBLÄTTER
leer = '<td></td>'
POLY = [(lambda x: -0.25*x**4+x*x+2, 'A'), (lambda x: 0.5*x**3-2*x, 'B'),
        (lambda x: 0.25*x**4-2*x*x+1, 'C'), (lambda x: -0.5*x**3+2*x+1, 'D')]

blatt1 = blatt(1, 'Globaler Verlauf', f"""
<li><b>Grundbegriffe.</b> Fülle die Tabelle aus. Achtung: Die höchste Potenz steht nicht immer vorne.
<table style="margin-top:5px"><tr><th style="width:30%">Funktion</th><th>Grad</th><th>Leitkoeffizient</th><th class="nb">y-Achsenabschnitt</th></tr>
{''.join(f'<tr><td>{"abcdef"[i]}) {f(t)}</td>{leer*3}</tr>' for i, t in enumerate(['f(x) = 3x⁴ − 2x² + 1', 'f(x) = −2x³ + 5x', 'f(x) = 4x − x⁵ + 7', f'f(x) = {fr(1,2)}x² − 3x⁶', 'f(x) = 8 − x² + x³', 'f(x) = −0,5x² + 4x − 6']))}
</table></li>
<li><b>Verlauf bestimmen.</b> Schreibe +∞ oder −∞ in die Tabelle.
<table style="margin-top:5px"><tr><th style="width:34%">Funktion</th><th>wichtigster Term</th><th>x → −∞: f(x) → …</th><th>x → +∞: f(x) → …</th></tr>
{''.join(f'<tr><td>{"abcdef"[i]}) {f(t)}</td>{leer*3}</tr>' for i, t in enumerate(['f(x) = 2x³ − 4x', 'f(x) = −x⁴ + 3x²', 'f(x) = 5x⁶ − 100x⁵', f'f(x) = −{fr(1,3)}x³ + x² + 2', 'f(x) = 7 − 2x', 'f(x) = 1000x² − x⁵']))}
</table></li>
<li><b>Zuordnen.</b> Welche Gleichung gehört zu welchem Graphen? Nutze Verlauf und y-Achsenabschnitt.
<div class="cols4" style="margin:6px 0">{''.join(f'<div class="center"><b>{n}</b><br>{plot(-4, 4, -4, 4, u=18, funcs=[(g, LILA, "", None)])}</div>' for g, n in POLY)}</div>
<div class="cols">
<div>① {f(f'f(x) = {fr(1,2)}x³ − 2x')} &nbsp;→ ____</div><div>② {f(f'f(x) = −{fr(1,2)}x³ + 2x + 1')} &nbsp;→ ____</div>
<div>③ {f(f'f(x) = {fr(1,4)}x⁴ − 2x² + 1')} &nbsp;→ ____</div><div>④ {f(f'f(x) = −{fr(1,4)}x⁴ + x² + 2')} &nbsp;→ ____</div></div></li>
<li><b>Selbst erfinden.</b> Gib jeweils eine passende Funktion an.
<div>a) Grad 3, Verlauf von links oben nach rechts unten: {f('f(x) =')} ____________________________</div>
<div style="margin-top:6px">b) Grad 4, Verlauf von links oben nach rechts oben, y-Achsenabschnitt −5: {f('f(x) =')} ________________</div></li>
""")

halb_a, halb_p = (lambda x: 0.25*x**4-2*x*x+1), (lambda x: 0.5*x**3-2*x)
blatt2 = blatt(2, 'Symmetrie', f"""
<li><b>Exponenten anschauen.</b> Achsensymmetrisch zur y-Achse (A), punktsymmetrisch zum Ursprung (P) oder keine Symmetrie (K)?
<div class="cols3" style="margin-top:5px;row-gap:11px">{''.join(f'<div>{"abcdefghi"[i]}) {f(t)} &nbsp;____</div>' for i, t in enumerate(['x⁴ − 3x²', '2x³ + x', 'x² + x', '−5x⁶ + 2x² − 4', 'x³ − 1', '7', '−x⁵ + 4x³ − x', '2x⁴ + 3x⁰ + x¹', f'{fr(1,5)}x⁷']))}</div></li>
<li><b>Rechnerisch nachweisen.</b> Berechne f(−x) und vergleiche mit f(x).
{teile('cols3', 'f(x) = x⁴ − 2x² + 3', 'f(x) = x³ − 5x', 'f(x) = x² + 4x')}{sp(4)}</li>
<li><b>Richtig oder falsch?</b> Begründe. Tipp: Klammern zuerst ausmultiplizieren.
<div>a) {f('f(x) = x³ + 2')} ist punktsymmetrisch zum Ursprung, weil 3 ungerade ist.</div>
<div>b) {f('f(x) = x² + 5')} ist achsensymmetrisch zur y-Achse.</div>
<div>c) {f('f(x) = x(x² − 4)')} ist achsensymmetrisch zur y-Achse, weil x² vorkommt.</div>
<div>d) {f('f(x) = (x + 1)²')} ist achsensymmetrisch zur y-Achse.</div>{sp(4)}</li>
<li><b>Graph ergänzen.</b> Zeichne die fehlende linke Hälfte.
<div class="cols" style="margin-top:4px"><div class="center">a) achsensymmetrisch zur y-Achse<br>{plot(-4, 4, -4, 4, u=19, funcs=[(halb_a, LILA, '', None, (0, 4))])}</div>
<div class="center">b) punktsymmetrisch zum Ursprung<br>{plot(-4, 4, -4, 4, u=19, funcs=[(halb_p, LILA, '', None, (0, 4))])}</div></div></li>
<li><b>Alles zusammen.</b> Fülle den Steckbrief aus.
<table style="margin-top:5px"><tr><th style="width:27%">Funktion</th><th>Grad</th><th>Verlauf (links … → rechts …)</th><th>Symmetrie</th><th>y-Achsenabschnitt</th></tr>
{''.join(f'<tr><td>{f(t)}</td>{leer*4}</tr>' for t in ['f(x) = −x⁴ + 4x²', 'g(x) = 2x³ − x', 'h(x) = x³ − 3x² + 4'])}</table></li>
""")

blatt3 = blatt(3, 'Nullstellen', f"""
<li><b>y-Achsenabschnitt.</b> Gib den Schnittpunkt mit der y-Achse an.
{teile('cols4', 'x² − 4x + 3', '−2x² + 5x', '2(x − 1)(x + 3)', '(x − 2)² − 1')}{sp(2)}</li>
<li><b>Satz vom Nullprodukt.</b> Gib die Lösungen an.
{teile('cols4', '(x − 4)(x + 1) = 0', '3x(x − 5) = 0', '(2x − 6)(x + 2) = 0', '−2(x + 7)² = 0')}{sp(3)}</li>
<li><b>Erst ausklammern,</b> dann Satz vom Nullprodukt.
{teile('cols4', 'x² − 6x = 0', '2x² + 8x = 0', '−x² + 3x = 0', '5x² = 10x')}{sp(5)}</li>
<li><b>Umformen und Wurzel ziehen.</b>
{teile('cols4', 'x² − 25 = 0', '2x² − 18 = 0', 'x² + 4 = 0', '(x − 1)² − 9 = 0')}{sp(5)}</li>
<li><b>pq-Formel.</b> Bei e) und f) zuerst durch die Zahl vor x² teilen.
{teile('cols3', 'x² − 4x + 3 = 0', 'x² + 6x + 5 = 0', 'x² − 2x + 1 = 0', 'x² + 2x + 3 = 0', '2x² − 4x − 16 = 0', '−x² + x + 6 = 0')}{sp(9)}</li>
<li><b>Welcher Weg ist der schnellste?</b> Entscheide zuerst, dann berechne die Nullstellen.
<table style="margin-top:5px"><tr><th style="width:30%">Funktion</th><th style="width:30%">Weg</th><th>Nullstellen</th></tr>
{''.join(f'<tr><td>{"abcd"[i]}) {f(t)}</td>{leer*2}</tr>' for i, t in enumerate(['f(x) = x² − 7x', 'f(x) = x² − x − 12', 'f(x) = 3x² − 12', 'f(x) = (x + 6)(x − 2)']))}</table>{sp(5)}</li>
""")

lfd_plot = dict(u=20, funcs=[(lambda x: (x+1)*(x-3), ROT, 'f', (4.1, 3.2)), (lambda x: -(x+4)*(x+2), BLAU, 'g', (-5.6, -3.4))])
blatt4 = blatt(4, 'Linearfaktordarstellung', f"""
<li><b>Aufstellen.</b> Schreibe die Funktion in der Form {f('f(x) = a(x − x₁)(x − x₂)')}.
<div class="cols" style="margin-top:4px"><div>a) a = 1, Nullstellen 2 und 5</div><div>b) a = −2, Nullstellen −1 und 3</div>
<div>c) a = {fr(1,2)}, Nullstellen 0 und −4</div><div>d) a = 3, doppelte Nullstelle 1</div></div>{sp(2)}</li>
<li><b>Zerlegen.</b> Berechne die Nullstellen und gib die Linearfaktordarstellung an, falls es sie gibt.
{teile('cols4', 'x² − 5x + 6', 'x² + 2x − 8', 'x² − 16', 'x² + 7x', '2x² − 2x − 12', '−x² + 4x − 3', 'x² − 10x + 25', 'x² + x + 1')}{sp(10)}</li>
<li><b>Zurück.</b> Multipliziere aus.
{teile('cols3', '(x − 2)(x + 5)', '−3(x − 1)(x + 1)', '2(x + 3)(x − 4)')}{sp(3)}</li>
<li><b>Aus dem Graphen.</b> Lies die Nullstellen ab und gib die Linearfaktordarstellung an. Bei f ist <span class="nb">a = 1</span>, bei g ist <span class="nb">a = −1</span>.
<div class="cols" style="align-items:center"><div>{plot(-6, 5, -5, 5, **lfd_plot)}</div>
<div>Nullstellen von f: ________________<br><br>f(x) = __________________________<br><br>Nullstellen von g: ________________<br><br>g(x) = __________________________</div></div></li>
<li><b>Fehler finden.</b> Was ist falsch? Schreibe es richtig auf.
<div>a) {f('2x² − 8 = (x − 2)(x + 2)')}</div>
<div>b) f hat a = 1 und die Nullstellen 3 und −1, also {f('f(x) = (x + 3)(x − 1)')}.</div>{sp(2)}</li>
""")

blatt5 = blatt(5, 'Gegenseitige Lage', f"""
<li><b>Ablesen und nachrechnen.</b> {f('f(x) = x² − 2')} und {f('g(x) = x')}
<div class="cols" style="grid-template-columns:200px 1fr;align-items:center"><div>{plot(-4, 4, -3, 5, u=20, funcs=[(lambda x: x*x-2, ROT, 'f', (-3.3, 4)), (lambda x: x, BLAU, 'g', (3.3, 2.4))])}</div>
<div>a) Lies die Schnittpunkte ab: S₁( ___ | ___ ), S₂( ___ | ___ )<br>b) Rechne nach:{sp(4)}</div></div></li>
<li><b>Parabel und Gerade.</b> Berechne die gemeinsamen Punkte. Schneidet, berührt oder verfehlt die Gerade die Parabel?
<div class="cols" style="margin-top:4px"><div>a) {f('f(x) = x² − 4x + 5')}, &nbsp;{f('g(x) = x + 1')}</div><div>b) {f('f(x) = x² + 2x')}, &nbsp;{f('g(x) = 4x − 1')}</div>
<div>c) {f('f(x) = x² + 3')}, &nbsp;{f('g(x) = x + 1')}</div><div>d) {f('f(x) = −x² + 4x + 1')}, &nbsp;{f('g(x) = −x − 5')}</div></div>{sp(13)}</li>
<li><b>Zwei Parabeln.</b> Berechne die Schnittpunkte.
<div style="margin-top:4px">a) {f('f(x) = x² − 2x')}, &nbsp;{f('g(x) = −x² + 4')}</div>
<div>b) {f('f(x) = 2x² + x − 3')}, &nbsp;{f('g(x) = x² + 3x')}</div>
<div>c) {f('f(x) = x² + 4x + 1')}, &nbsp;{f('g(x) = x² + 2x − 3')} &nbsp;<span class="small">Was passiert mit x²?</span></div>{sp(9)}</li>
<li><b>Nur die Anzahl.</b> Wie viele gemeinsame Punkte hat {f('f(x) = x²')} mit der Geraden? Es reicht die Diskriminante D.
{teile('cols3', 'g(x) = 2x + 3', 'g(x) = 2x − 1', 'g(x) = 2x − 5')}{sp(4)}</li>
<li><b>Prüfungstraining: alles in einer Aufgabe.</b> {f('f(x) = x² − 2x − 3')} und {f('g(x) = x − 3')}
<div class="cols" style="grid-template-columns:1fr 222px"><div>
a) Beschreibe den globalen Verlauf von f.<br>b) Ist f symmetrisch zur y-Achse oder zum Ursprung?<br>c) Gib den y-Achsenabschnitt von f an.<br>d) Berechne die Nullstellen von f.<br>
e) Gib die Linearfaktordarstellung von f an.<br>f) Berechne die Schnittpunkte von f und g.<br>g) Zeichne beide Graphen.{sp(5)}</div>
<div>{plot(-5, 6, -5, 6, u=20)}</div></div>{sp(4)}</li>
""")

# ==================================================================== LÖSUNGEN
loes = f"""
<div class="page">
<h1>Lösungen <small>Erst selbst rechnen, dann vergleichen!</small></h1>
<h2 class="poly">Blatt 1 · Globaler Verlauf</h2>
<div class="cols sol"><div>
<p><b>1)</b> (Grad / Leitkoeffizient / y-Achsenabschnitt)<br>a) 4 / 3 / 1 &nbsp; b) 3 / −2 / 0 &nbsp; c) 5 / −1 / 7<br>d) 6 / −3 / 0 &nbsp; e) 3 / 1 / 8 &nbsp; f) 2 / −0,5 / −6</p>
<p><b>3)</b> ① → B &nbsp; ② → D &nbsp; ③ → C &nbsp; ④ → A</p>
<p><b>4)</b> Beispiele: a) f(x) = −x³ + 2x (Hauptsache Minus vor x³)<br>b) f(x) = x⁴ − 5 (Plus vor x⁴, am Ende −5)</p>
</div><div>
<p><b>2)</b> (wichtigster Term: links / rechts)<br>a) 2x³: −∞ / +∞<br>b) −x⁴: −∞ / −∞<br>c) 5x⁶: +∞ / +∞<br>d) −⅓x³: +∞ / −∞<br>e) −2x: +∞ / −∞<br>f) −x⁵: +∞ / −∞</p>
</div></div>

<h2 class="poly">Blatt 2 · Symmetrie</h2>
<div class="cols sol"><div>
<p><b>1)</b> a) A &nbsp; b) P &nbsp; c) K &nbsp; d) A &nbsp; e) K &nbsp; f) A (7 = 7x⁰) &nbsp; g) P &nbsp; h) K &nbsp; i) P</p>
<p><b>2)</b> a) f(−x) = x⁴ − 2x² + 3 = f(x) → achsensymmetrisch<br>b) f(−x) = −x³ + 5x = −f(x) → punktsymmetrisch<br>c) f(−x) = x² − 4x, weder f(x) noch −f(x) → keine</p>
<p><b>3)</b> a) falsch: 2 = 2x⁰, Exponenten 3 und 0 gemischt → keine<br>b) richtig: Exponenten 2 und 0<br>c) falsch: x³ − 4x → punktsymmetrisch zum Ursprung<br>d) falsch: x² + 2x + 1, gemischt → keine Symmetrie zur y-Achse</p>
</div><div>
<p><b>4)</b></p><div class="cols"><div>{plot(-4, 4, -4, 4, u=15, funcs=[(halb_a, LILA, '', None)])}</div><div>{plot(-4, 4, -4, 4, u=15, funcs=[(halb_p, LILA, '', None)])}</div></div>
<p style="margin-top:6px"><b>5)</b> f: Grad 4, links unten → rechts unten, achsensymmetrisch, 0<br>g: Grad 3, links unten → rechts oben, punktsymmetrisch, 0<br>h: Grad 3, links unten → rechts oben, keine Symmetrie, 4</p>
</div></div>

<h2 class="quad">Blatt 3 · Nullstellen</h2>
<div class="cols sol"><div>
<p><b>1)</b> a) (0|3) &nbsp; b) (0|0) &nbsp; c) 2·(−1)·3 → (0|−6) &nbsp; d) 4 − 1 → (0|3)</p>
<p><b>2)</b> a) 4; −1 &nbsp; b) 0; 5 &nbsp; c) 3; −2 &nbsp; d) −7 (doppelt)</p>
<p><b>3)</b> a) x(x − 6) → 0; 6 &nbsp; b) 2x(x + 4) → 0; −4<br>c) −x(x − 3) → 0; 3 &nbsp; d) 5x(x − 2) → 0; 2</p>
<p><b>4)</b> a) x² = 25 → ±5 &nbsp; b) x² = 9 → ±3<br>c) x² = −4 → keine Lösung &nbsp; d) x − 1 = ±3 → 4; −2</p>
</div><div>
<p><b>5)</b> a) 2 ± {rt('4 − 3')} = 2 ± 1 → 3; 1<br>b) −3 ± {rt('9 − 5')} = −3 ± 2 → −1; −5<br>c) 1 ± {rt('1 − 1')} → 1 (doppelt)<br>d) −1 ± {rt('1 − 3')} → keine Lösung<br>
e) x² − 2x − 8 = 0 → 1 ± 3 → 4; −2<br>f) x² − x − 6 = 0 → 0,5 ± 2,5 → 3; −2</p>
<p><b>6)</b> a) Ausklammern: 0; 7 &nbsp; b) pq: 0,5 ± 3,5 → 4; −3<br>c) Umformen: x² = 4 → ±2 &nbsp; d) Nullprodukt: −6; 2</p>
</div></div>
</div>

<div class="page">
<h2 class="quad" style="margin-top:0">Blatt 4 · Linearfaktordarstellung</h2>
<div class="cols sol"><div>
<p><b>1)</b> a) (x − 2)(x − 5) &nbsp; b) −2(x + 1)(x − 3)<br>c) ½x(x + 4) &nbsp; d) 3(x − 1)²</p>
<p><b>2)</b> a) 2,5 ± 0,5 → (x − 2)(x − 3)<br>b) −1 ± 3 → (x − 2)(x + 4)<br>c) ±4 → (x − 4)(x + 4)<br>d) 0; −7 → x(x + 7)<br>
e) x² − x − 6 = 0 → 3; −2 → 2(x − 3)(x + 2)<br>f) x² − 4x + 3 = 0 → 1; 3 → −(x − 1)(x − 3)<br>g) 5 (doppelt) → (x − 5)²<br>h) {rt('0,25 − 1')} → keine Nullstellen, nicht zerlegbar</p>
</div><div>
<p><b>3)</b> a) x² + 3x − 10 &nbsp; b) −3x² + 3 &nbsp; c) 2x² − 2x − 24</p>
<p><b>4)</b> f: Nullstellen −1; 3 → f(x) = (x + 1)(x − 3)<br>g: Nullstellen −4; −2 → g(x) = −(x + 4)(x + 2)</p>
<p><b>5)</b> a) Der Faktor a = 2 fehlt: 2(x − 2)(x + 2)<br>b) Vorzeichen falsch: f(x) = (x − 3)(x + 1)</p>
</div></div>

<h2 class="quad">Blatt 5 · Gegenseitige Lage</h2>
<div class="cols sol"><div>
<p><b>1)</b> S₁(2|2), S₂(−1|−1)<br>x² − 2 = x → x² − x − 2 = 0 → 0,5 ± 1,5 → 2; −1</p>
<p><b>2)</b> a) x² − 5x + 4 = 0 → 2,5 ± 1,5 → 4; 1<br><b>S₁(4|5), S₂(1|2)</b>, schneidet<br>
b) x² − 2x + 1 = 0 → 1 ± 0 → <b>S(1|3)</b>, berührt<br>
c) x² − x + 2 = 0 → {rt('0,25 − 2')} → <b>kein</b> gemeinsamer Punkt<br>
d) −x² + 5x + 6 = 0 → x² − 5x − 6 = 0 → 2,5 ± 3,5 → 6; −1<br><b>S₁(6|−11), S₂(−1|−4)</b>, schneidet</p>
<p><b>3)</b> a) 2x² − 2x − 4 = 0 → x² − x − 2 = 0 → 2; −1<br><b>S₁(2|0), S₂(−1|3)</b><br>
b) x² − 2x − 3 = 0 → 1 ± 2 → 3; −1<br><b>S₁(3|18), S₂(−1|−2)</b><br>
c) x² fällt weg: 2x + 4 = 0 → x = −2 → <b>S(−2|−3)</b></p>
</div><div>
<p><b>4)</b> a) x² − 2x − 3 = 0: D = 1 + 3 = 4 → 2 Punkte<br>b) x² − 2x + 1 = 0: D = 1 − 1 = 0 → 1 Punkt<br>c) x² − 2x + 5 = 0: D = 1 − 5 = −4 → kein Punkt</p>
<p><b>5)</b> a) Grad 2, +1 vor x²: links oben → rechts oben,<br>f(x) → +∞ für x → −∞ und für x → +∞<br>b) nein, Exponenten 2, 1, 0 gemischt<br>c) (0|−3)<br>d) 1 ± 2 → 3; −1<br>e) f(x) = (x − 3)(x + 1)<br>
f) x² − 2x − 3 = x − 3 → x² − 3x = 0 → x(x − 3) = 0 → 0; 3<br><b>S₁(0|−3), S₂(3|0)</b><br>g)</p>
{plot(-5, 6, -5, 6, u=17, funcs=[(lambda x: x*x-2*x-3, ROT, 'f', (-2.6, 3.4)), (lambda x: x-3, BLAU, 'g', (5.2, 1.4))], points=[(0, -3, '', '#222'), (3, 0, '', '#222')])}
</div></div>
</div>
"""

files = {
    'Lernblaetter.html': doc('Lernblätter', lern),
    'Arbeitsblaetter.html': doc('Arbeitsblätter', blatt1 + blatt2 + blatt3 + blatt4 + blatt5),
    'Arbeitsblaetter_Loesungen.html': doc('Lösungen zu den Arbeitsblättern', loes),
}
if __name__ == '__main__':
    for name, html in files.items():
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
            fh.write(html)
    print('ok')
