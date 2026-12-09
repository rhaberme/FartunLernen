#!/usr/bin/env python3
"""Erzeugt Lernflyer, Aufgabenblätter und Lösungen als HTML (danach -> PDF)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
U = 22  # Pixel pro Einheit


def plot(xmin, xmax, ymin, ymax, funcs=(), points=(), u=U, labels=True):
    w, h = (xmax - xmin) * u, (ymax - ymin) * u
    X = lambda x: (x - xmin) * u
    Y = lambda y: (ymax - y) * u
    s = [f'<svg class="plot" width="{w+2}" height="{h+2}" viewBox="-1 -1 {w+2} {h+2}" xmlns="http://www.w3.org/2000/svg">']
    for i in range(xmin, xmax + 1):
        s.append(f'<line x1="{X(i)}" y1="0" x2="{X(i)}" y2="{h}" stroke="#cfd8e3" stroke-width="0.7"/>')
    for j in range(ymin, ymax + 1):
        s.append(f'<line x1="0" y1="{Y(j)}" x2="{w}" y2="{Y(j)}" stroke="#cfd8e3" stroke-width="0.7"/>')
    # Achsen
    s.append(f'<line x1="0" y1="{Y(0)}" x2="{w}" y2="{Y(0)}" stroke="#222" stroke-width="1.4"/>')
    s.append(f'<line x1="{X(0)}" y1="0" x2="{X(0)}" y2="{h}" stroke="#222" stroke-width="1.4"/>')
    s.append(f'<polygon points="{w},{Y(0)} {w-7},{Y(0)-4} {w-7},{Y(0)+4}" fill="#222"/>')
    s.append(f'<polygon points="{X(0)},0 {X(0)-4},7 {X(0)+4},7" fill="#222"/>')
    s.append(f'<text x="{w-10}" y="{Y(0)+15}" font-size="12" font-style="italic">x</text>')
    s.append(f'<text x="{X(0)+6}" y="11" font-size="12" font-style="italic">y</text>')
    if labels:
        for i in range(xmin + 1, xmax):
            if i != 0:
                s.append(f'<text x="{X(i)}" y="{Y(0)+11}" font-size="8" text-anchor="middle" fill="#555">{i}</text>')
        for j in range(ymin + 1, ymax):
            if j != 0:
                s.append(f'<text x="{X(0)-3}" y="{Y(j)+3}" font-size="8" text-anchor="end" fill="#555">{j}</text>')
    s.append(f'<defs><clipPath id="c{w}{h}{xmin}"><rect x="0" y="0" width="{w}" height="{h}"/></clipPath></defs>')
    for fn, color, label, lx in funcs:
        pts, n = [], 400
        for k in range(n + 1):
            x = xmin + (xmax - xmin) * k / n
            y = fn(x)
            if ymin - 5 < y < ymax + 5:
                pts.append(f'{X(x):.1f},{Y(y):.1f}')
        s.append(f'<polyline clip-path="url(#c{w}{h}{xmin})" points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.2"/>')
        if label:
            ly = fn(lx)
            s.append(f'<text x="{X(lx)+5}" y="{Y(ly)-5}" font-size="13" font-weight="bold" fill="{color}">{label}</text>')
    for px, py, name, color in points:
        s.append(f'<circle cx="{X(px)}" cy="{Y(py)}" r="3.2" fill="{color}"/>')
        s.append(f'<text x="{X(px)+5}" y="{Y(py)-5}" font-size="11" font-weight="bold" fill="{color}">{name}</text>')
    s.append('</svg>')
    return ''.join(s)


CSS = """
@page { size: A4; margin: 13mm 14mm; }
* { box-sizing: border-box; }
body { font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10.2pt; line-height: 1.32; color: #1d2430; margin: 0; }
h1 { font-size: 19pt; margin: 0 0 2px; color: #123b6d; }
h1 small { font-size: 10pt; color: #6b7686; font-weight: normal; display: block; margin-top: 2px; }
h2 { font-size: 13pt; margin: 9px 0 4px; padding: 4px 9px; border-radius: 5px; color: #fff; }
h3 { font-size: 11pt; margin: 8px 0 3px; color: #123b6d; }
.lin h2, h2.lin { background: #1f6fb2; }
.quad h2, h2.quad { background: #b5482f; }
.pot h2, h2.pot { background: #2e8a57; }
.page { page-break-after: always; }
.page:last-child { page-break-after: auto; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; }
.cols3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6px 14px; }
.box { border: 1.5px solid #c9d3df; border-radius: 7px; padding: 6px 10px; margin: 5px 0; break-inside: avoid; }
.key { background: #fff7d6; border-color: #e9c84a; }
.warn { background: #fdecea; border-color: #e8a29a; }
.ex { background: #eef5fb; border-color: #a9c7e3; }
.f { font-family: "Cambria Math", "STIX Two Math", "Times New Roman", serif; font-size: 12pt; white-space: nowrap; }
.big { font-size: 14pt; }
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 0.92em; margin: 0 2px; }
.frac > span:first-child { border-bottom: 1px solid currentColor; padding: 0 2px; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #c9d3df; padding: 3px 6px; vertical-align: top; text-align: left; }
th { background: #eef2f6; }
ol.tasks > li { margin-bottom: 9px; break-inside: avoid; }
ol.sub { list-style: lower-alpha; padding-left: 20px; }
.head { display: flex; justify-content: space-between; border-bottom: 2px solid #123b6d; padding-bottom: 4px; margin-bottom: 6px; }
.name { font-size: 9.5pt; color: #555; align-self: flex-end; }
.space { border-bottom: 1px dotted #aaa; height: 22px; }
.center { text-align: center; }
.sol li { margin-bottom: 3px; }
.small { font-size: 9pt; color: #555; }
.tag { display:inline-block; background:#123b6d; color:#fff; border-radius:4px; padding:0 6px; font-size:9pt; margin-right:4px; }
"""


def doc(title, body):
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'


def fr(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'


# ---------------------------------------------------------------- LERNFLYER
flyer = f"""
<div class="page lin">
<h1>Lernflyer Mathe – Klassenarbeit <small>Lineare Funktionen · Quadratische Funktionen · Potenzgesetze</small></h1>

<h2>1 · Lineare Funktionen</h2>
<div class="cols">
<div>
<div class="box key"><span class="f big">f(x) = m·x + b</span><br>
<b>m</b> = Steigung &nbsp;(m&gt;0 steigt, m&lt;0 fällt, m=0 waagerecht)<br>
<b>b</b> = y-Achsenabschnitt (Schnittpunkt mit der y-Achse: (0|b))</div>

<h3>Zeichnen in 3 Schritten</h3>
<ol style="margin:0;padding-left:18px">
<li><b>b</b> auf der y-Achse markieren.</li>
<li><b>Steigungsdreieck</b>: von dort <b>1 nach rechts, m nach oben</b> (bei negativem m nach unten).<br>
Bei Bruch m = <span class="f">{fr('2','3')}</span>: <b>3 nach rechts, 2 nach oben</b>.</li>
<li>Beide Punkte mit dem Lineal verbinden.</li>
</ol>

<h3>Ablesen aus dem Graphen</h3>
<ul style="margin:0;padding-left:18px">
<li><b>b</b>: Wo schneidet die Gerade die y-Achse?</li>
<li><b>m</b>: Zwei <i>gut ablesbare</i> Gitterpunkte suchen, Steigungsdreieck:
<span class="f">m = {fr('Δy','Δx')} = {fr('hoch/runter','nach rechts')}</span></li>
</ul>
</div>
<div class="center">
{plot(-3, 5, -3, 5, u=18, funcs=[(lambda x: 2/3*x+1, '#1f6fb2', 'f', 3.6)], points=[(0,1,'b = 1','#b5482f'),(3,3,'','#1f6fb2')])}
<div class="small">f(x) = <span class="f">{fr('2','3')}</span>x + 1 &nbsp;→ Start bei (0|1), 3 rechts, 2 hoch</div>
</div>
</div>

<div class="cols">
<div class="box ex">
<b>Gleichung aus 2 Punkten</b> &nbsp;P(x₁|y₁), Q(x₂|y₂)<br>
① <span class="f">m = {fr('y₂ − y₁','x₂ − x₁')}</span><br>
② einen Punkt in <span class="f">y = mx + b</span> einsetzen → b ausrechnen<br>
<b>Bsp.:</b> P(1|3), Q(3|7): <span class="f">m = {fr('7 − 3','3 − 1')} = {fr('4','2')} = 2</span><br>
P einsetzen: 3 = 2·1 + b → <b>b = 1</b> → <b>f(x) = 2x + 1</b>
</div>
<div class="box ex">
<b>Gleichung aus 1 Punkt + Steigung</b><br>
m einsetzen, Punkt einsetzen, nach b auflösen: <span class="f">b = y − m·x</span><br>
<b>Bsp.:</b> m = −3, P(2|1): 1 = −3·2 + b → 1 = −6 + b → <b>b = 7</b><br>→ <b>f(x) = −3x + 7</b><br>
<span class="small">Parallele Geraden haben <b>dieselbe Steigung m</b>.</span>
</div>
</div>
<div class="cols">
<div class="box"><b>Nullstelle</b> (Schnitt mit x-Achse): f(x) = 0 setzen.<br>
2x − 6 = 0 → 2x = 6 → <b>x = 3</b> &nbsp;→ N(3|0)</div>
<div class="box"><b>Punktprobe</b>: Liegt P(4|2) auf f(x)=2x−6?<br>
x einsetzen: 2·4 − 6 = 2 = y → P liegt auf der Geraden.</div>
</div>

<h2 class="pot">3 · Potenzgesetze</h2>
<div class="cols">
<table>
<tr><th>Regel</th><th>Beispiel</th></tr>
<tr><td class="f">aᵐ · aⁿ = aᵐ⁺ⁿ</td><td class="f">x³ · x⁴ = x⁷</td></tr>
<tr><td class="f">aᵐ : aⁿ = aᵐ⁻ⁿ</td><td class="f">x⁸ : x⁵ = x³</td></tr>
<tr><td class="f">(aᵐ)ⁿ = aᵐ·ⁿ</td><td class="f">(x²)⁵ = x¹⁰</td></tr>
<tr><td class="f">aⁿ · bⁿ = (a·b)ⁿ</td><td class="f">2³·5³ = 10³ = 1000</td></tr>
<tr><td class="f">aⁿ : bⁿ = (a:b)ⁿ</td><td class="f">6⁴ : 3⁴ = 2⁴ = 16</td></tr>
</table>
<table>
<tr><th>Sonderfälle</th><th>Beispiel</th></tr>
<tr><td class="f">a⁰ = 1</td><td class="f">7⁰ = 1</td></tr>
<tr><td class="f">a⁻ⁿ = {fr('1','aⁿ')}</td><td class="f">2⁻³ = {fr('1','8')}</td></tr>
<tr><td class="f">a<sup>1/n</sup> = <sup>n</sup>√a</td><td class="f">9<sup>1/2</sup> = √9 = 3</td></tr>
<tr><td class="f">a<sup>m/n</sup> = <sup>n</sup>√aᵐ</td><td class="f">8<sup>2/3</sup> = (∛8)² = 4</td></tr>
</table>
</div>
<div class="box warn"><b>Typische Fehler:</b>
&nbsp; x² + x³ ≠ x⁵ (Plus: <b>nicht</b> zusammenfassbar!) &nbsp;·&nbsp;
(a+b)² ≠ a²+b² &nbsp;·&nbsp; −3² = −9, aber (−3)² = 9 &nbsp;·&nbsp; a⁻² ≠ −a² &nbsp;·&nbsp; (2x)³ = 8x³ (Zahl <b>auch</b> potenzieren!)</div>
</div>

<div class="page quad">
<h2>2 · Quadratische Funktionen</h2>
<div class="cols">
<div>
<div class="box key">
<b>Bedeutung von a</b> (Zahl vor dem x²):<br>
a &gt; 0: nach <b>oben</b> offen ∪ &nbsp;&nbsp; a &lt; 0: nach <b>unten</b> offen ∩<br>
|a| &gt; 1: <b>gestreckt</b> (schmaler) &nbsp; |a| &lt; 1: <b>gestaucht</b> (breiter)<br>
a = 1: Normalparabel
</div>
</div>
<div class="center">
{plot(-4, 5, -3, 5, u=19, funcs=[(lambda x: (x-1)**2-2, '#b5482f', 'f', 3.1), (lambda x: -0.5*(x+1)**2+4, '#1f6fb2','g', -3.6)], points=[(1,-2,'S(1|−2)','#b5482f'),(-1,4,'S(−1|4)','#1f6fb2')])}
<div class="small">f(x)=(x−1)²−2 &nbsp; g(x)=−½(x+1)²+4</div>
</div>
</div>

<h3>Die 3 Darstellungsformen</h3>
<table>
<tr><th style="width:24%">Form</th><th style="width:28%">Gleichung</th><th>Was man direkt sieht</th></tr>
<tr><td><b>Allgemeine Form</b><br><span class="small">(Normalform / Polynomform)</span></td><td class="f big">f(x) = ax² + bx + c</td><td><b>c</b> = y-Achsenabschnitt (0|c)</td></tr>
<tr><td><b>Scheitelpunktform</b></td><td class="f big">f(x) = a(x − d)² + e</td><td>Scheitelpunkt <b>S(d|e)</b> &nbsp; <span class="small">Achtung Vorzeichen: (x<b>+</b>3)² → d = <b>−3</b></span></td></tr>
<tr><td><b>Faktorisierte Form</b><br><span class="small">(Nullstellen-/Linearfaktorform)</span></td><td class="f big">f(x) = a(x − x₁)(x − x₂)</td><td>Nullstellen <b>x₁</b> und <b>x₂</b> &nbsp;<span class="small">(x+2) → x = −2</span></td></tr>
</table>

<h3>Umwandeln – Beispiel f(x) = x² − 6x + 5 in alle Formen</h3>
<div class="cols">
<div class="box ex"><span class="tag">Allg. → Scheitel</span><b>Quadratische Ergänzung</b><br>
<span class="f">x² − 6x + 5</span><br>
<span class="f">= x² − 6x <b style="color:#b5482f">+ 3² − 3²</b> + 5</span> <span class="small">(Hälfte von 6 = 3, quadriert)</span><br>
<span class="f">= (x − 3)² − 9 + 5</span><br>
<span class="f">= <b>(x − 3)² − 4</b></span> &nbsp;→ <b>S(3|−4)</b><br>
<span class="small">Falls a ≠ 1: erst a aus den x-Termen ausklammern!<br>
Schnellweg: <span class="f">x<sub>S</sub> = −{fr('b','2a')}</span>, &nbsp;y<sub>S</sub> = f(x<sub>S</sub>)</span>
</div>
<div class="box ex"><span class="tag">Allg. → Faktorisiert</span><b>Nullstellen berechnen</b><br>
x² − 6x + 5 = 0 &nbsp;(p = −6, q = 5)<br>
<span class="f">x = 3 ± √(9 − 5) = 3 ± 2</span><br>
x₁ = 1, x₂ = 5 → <b>f(x) = (x − 1)(x − 5)</b><br>
<span class="tag" style="margin-top:4px">Zurück → Allg.</span> einfach <b>ausmultiplizieren</b>:<br>
(x−3)²−4 = x²−6x+9−4 = x²−6x+5 <br>
<span class="small">Binomisch: (x−d)² = x² − 2dx + d²</span>
</div>
</div>

<h3>Nullstellen berechnen: f(x) = 0</h3>
<div class="cols">
<div class="box key"><b>pq-Formel</b> (nur wenn a = 1, sonst erst durch a teilen!)<br>
x² + px + q = 0 &nbsp;⇒&nbsp; <span class="f big">x = −{fr('p','2')} ± √(({fr('p','2')})² − q)</span></div>
<div class="box key"><b>abc-Formel</b> (Mitternachtsformel)<br>
ax² + bx + c = 0 &nbsp;⇒&nbsp; <span class="f big">x = {fr('−b ± √(b² − 4ac)','2a')}</span></div>
</div>
<div class="cols">
<div class="box"><b>Wurzel (Diskriminante) prüfen:</b><br>
&gt; 0 → <b>2</b> Nullstellen &nbsp;|&nbsp; = 0 → <b>1</b> (Scheitel auf x-Achse) &nbsp;|&nbsp; &lt; 0 → <b>keine</b></div>
<div class="box"><b>Abkürzungen ohne Formel:</b><br>
• kein c: <b>x ausklammern</b>: 2x²−8x = 2x(x−4)=0 → x=0, x=4<br>
• kein b: x² − 9 = 0 → x² = 9 → <b>x = ±3</b><br>
• Scheitelform: (x−3)² − 4 = 0 → (x−3)² = 4 → x−3 = ±2 → 1; 5</div>
</div>
<div class="box warn"><b>Checkliste vor der Abgabe:</b> Vorzeichen bei p und q mitgenommen? · Bei a≠1 vorher durch a geteilt? · Bei (x+d)² ist der Scheitel bei <b>−d</b> · Ergebnis durch Einsetzen prüfen (f(x₁) = 0?)</div>
</div>
"""

# ---------------------------------------------------------------- AUFGABEN
def head(title, cls):
    return f'<div class="head"><h1 style="color:inherit">{title}</h1><div class="name">Name: ____________________ &nbsp; Datum: __________</div></div>'


blank = plot(-6, 6, -6, 6, u=21)

blatt1 = f"""
<div class="page lin">
{head('Aufgabenblatt 1 · Lineare Funktionen', 'lin')}
<ol class="tasks">
<li><b>Zeichnen.</b> Zeichne die Graphen in das Koordinatensystem (Steigungsdreieck einzeichnen!).
<div class="cols" style="align-items:start">
<ol class="sub">
<li><span class="f">f(x) = 2x − 3</span></li>
<li><span class="f">g(x) = −{fr('1','2')}x + 2</span></li>
<li><span class="f">h(x) = {fr('3','4')}x − 1</span></li>
<li><span class="f">k(x) = −x + 4</span></li>
<li><span class="f">l(x) = −3</span></li>
</ol>
<div>{blank}</div>
</div></li>

<li><b>Ablesen.</b> Bestimme die Funktionsgleichungen der drei Geraden.
<div class="cols" style="align-items:center">
<div>{plot(-6, 6, -5, 6, u=21, funcs=[(lambda x: 2*x-1, '#1f6fb2', 'f', 2.6), (lambda x: -x/3+3, '#b5482f', 'g', -5.6), (lambda x: 0.5*x-3, '#2e8a57', 'h', 4.3)])}</div>
<div>f(x) = ______________________<br><br>g(x) = ______________________<br><br>h(x) = ______________________<br><br>
<span class="small">Tipp: Erst b an der y-Achse ablesen, dann ein Steigungsdreieck zu einem Gitterpunkt.</span></div>
</div></li>
</ol>
</div>

<div class="page lin">
<ol class="tasks" start="3">
<li><b>Gerade durch zwei Punkte.</b> Bestimme die Funktionsgleichung.
<div class="cols"><ol class="sub">
<li>A(1|5), B(3|9)</li><li>A(−2|4), B(2|−4)</li></ol>
<ol class="sub" start="3"><li>A(0|−1), B(4|1)</li><li>A(−3|1), B(3|5)</li></ol></div>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Ein Punkt und Steigung.</b> Bestimme die Funktionsgleichung.
<ol class="sub">
<li>Steigung m = 3, Punkt P(2|1)</li>
<li>Steigung m = −{fr('1','2')}, Punkt P(4|−1)</li>
<li>Die Gerade ist parallel zu y = 4x − 2 und geht durch P(−1|3).</li>
</ol>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Nullstelle & Punktprobe.</b> Gegeben ist f(x) = −2x + 6.
<ol class="sub">
<li>Berechne die Nullstelle.</li>
<li>Prüfe rechnerisch, ob P(5|−4) und Q(−1|7) auf dem Graphen liegen.</li>
</ol>
<div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Anwendung.</b> Ein Handytarif kostet 5 € Grundgebühr im Monat plus 0,10 € pro Minute.
<ol class="sub">
<li>Stelle die Funktionsgleichung auf (x = Minuten, f(x) = Kosten in €).</li>
<li>Was kostet ein Monat mit 120 Minuten?</li>
<li>Wie viele Minuten kann man für 25 € telefonieren?</li>
</ol>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>
</ol>
</div>
"""

blatt2 = f"""
<div class="page quad">
{head('Aufgabenblatt 2 · Quadratische Funktionen', 'quad')}
<ol class="tasks">
<li><b>Scheitelpunktform lesen.</b> Gib Scheitelpunkt, Öffnung (oben/unten) und Form (gestreckt/gestaucht/Normalparabel) an.
<div class="cols3">
<div>a) <span class="f">f(x) = (x − 2)² + 1</span></div>
<div>b) <span class="f">f(x) = −2(x + 3)² + 4</span></div>
<div>c) <span class="f">f(x) = 0,5x² − 3</span></div></div>
<div class="space"></div><div class="space"></div></li>

<li><b>Scheitelpunktform → allgemeine Form.</b> Multipliziere aus.
<div class="cols3">
<div>a) <span class="f">(x − 2)² + 1</span></div>
<div>b) <span class="f">−2(x + 3)² + 4</span></div>
<div>c) <span class="f">3(x − 1)² − 5</span></div></div>
<div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Allgemeine Form → Scheitelpunktform</b> (quadratische Ergänzung). Gib den Scheitelpunkt an.
<div class="cols"><div>a) <span class="f">f(x) = x² + 4x + 1</span></div><div>b) <span class="f">f(x) = x² − 10x + 20</span></div>
<div>c) <span class="f">f(x) = 2x² − 8x + 3</span></div><div>d) <span class="f">f(x) = −x² + 6x − 4</span></div></div>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Nullstellen berechnen.</b> Wähle jeweils den schnellsten Weg!
<div class="cols"><div>a) <span class="f">x² − 7x + 10 = 0</span></div><div>b) <span class="f">x² + 2x − 8 = 0</span></div>
<div>c) <span class="f">2x² − 8x − 10 = 0</span></div><div>d) <span class="f">x² − 9 = 0</span></div>
<div>e) <span class="f">3x² + 12x = 0</span></div><div>f) <span class="f">x² + 2x + 5 = 0</span></div>
<div>g) <span class="f">x² − 6x + 9 = 0</span></div><div>h) <span class="f">(x − 1)² − 4 = 0</span></div></div>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>
</ol>
</div>

<div class="page quad">
<ol class="tasks" start="5">
<li><b>Faktorisierte Form.</b>
<ol class="sub">
<li>Gegeben: <span class="f">f(x) = 2(x − 1)(x + 3)</span>. Gib die Nullstellen an, bringe f in die allgemeine Form und bestimme den Scheitelpunkt.<br><span class="small">Tipp: Der Scheitel liegt genau in der Mitte zwischen den Nullstellen.</span></li>
<li>Schreibe <span class="f">f(x) = x² − x − 6</span> in faktorisierter Form.</li>
</ol>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Alle drei Formen.</b> Gegeben ist <span class="f">f(x) = x² − 2x − 3</span>.
<div class="cols" style="align-items:start">
<ol class="sub">
<li>Gib den y-Achsenabschnitt an.</li>
<li>Bestimme die Scheitelpunktform und den Scheitelpunkt.</li>
<li>Berechne die Nullstellen und gib die faktorisierte Form an.</li>
<li>Zeichne den Graphen.</li>
</ol>
<div>{plot(-4, 5, -5, 5, u=19)}</div>
</div>
<div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Ablesen.</b> Lies Scheitelpunkt und Nullstellen ab. Gib die Funktion in <b>Scheitelpunktform</b> und in <b>faktorisierter Form</b> an.<br>
<span class="small">Bei g ist a = −½. (Kontrolle: Gehe vom Scheitel 2 nach rechts – wie weit geht es runter?)</span>
<div class="cols" style="align-items:center">
<div>{plot(-5, 6, -5, 4, u=20, funcs=[(lambda x: (x+1)**2-4, '#b5482f', 'f', 0.8), (lambda x: -0.5*(x-2)**2+2, '#1f6fb2', 'g', 4.4)])}</div>
<div>f: S( ___ | ___ ), Nullstellen: ________<br>f(x) = ____________________<br>f(x) = ____________________<br><br>
g: S( ___ | ___ ), Nullstellen: ________<br>g(x) = ____________________<br>g(x) = ____________________</div>
</div></li>
</ol>
</div>
"""

blatt3 = f"""
<div class="page pot">
{head('Aufgabenblatt 3 · Potenzgesetze', 'pot')}
<ol class="tasks">
<li><b>Vereinfache.</b>
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">a³ · a⁵</span></div><div>b) <span class="f">x⁷ : x³</span></div><div>c) <span class="f">(y²)⁴</span></div><div>d) <span class="f">2³ · 5³</span></div>
<div>e) <span class="f">12⁴ : 4⁴</span></div><div>f) <span class="f">x⁰</span></div><div>g) <span class="f">b⁻³ · b⁵</span></div><div>h) <span class="f">(2a²)³</span></div>
</div><div class="space"></div><div class="space"></div></li>

<li><b>Negative und gebrochene Exponenten.</b> Schreibe als Bruch, Potenz oder berechne.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">2⁻³</span></div><div>b) <span class="f">10⁻²</span></div><div>c) <span class="f">{fr('1','x⁴')}</span> als Potenz</div><div>d) <span class="f">√x</span> als Potenz</div>
<div>e) <span class="f">∛(a²)</span> als Potenz</div><div>f) <span class="f">16<sup>1/2</sup></span></div><div>g) <span class="f">8<sup>2/3</sup></span></div><div>h) <span class="f">27<sup>−1/3</sup></span></div>
</div><div class="space"></div><div class="space"></div></li>

<li><b>Vereinfache so weit wie möglich</b> (Ergebnis ohne negative Exponenten).
<div class="cols3">
<div>a) <span class="f">(3x²y)² · x⁻³</span></div>
<div>b) <span class="f">{fr('a⁴ b⁻²','a² b³')}</span></div>
<div>c) <span class="f">{fr('(x³)² · x⁻⁴','x')}</span></div>
<div>d) <span class="f">(2a⁻¹)⁻²</span></div>
<div>e) <span class="f">{fr('6x⁵y³','2x²y⁴')}</span></div>
<div>f) <span class="f">x<sup>1/2</sup> · x<sup>3/2</sup></span></div>
</div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>

<li><b>Richtig oder falsch?</b> Korrigiere die falschen Aussagen.
<div class="cols3">
<div>a) <span class="f">a² · a³ = a⁶</span></div><div>b) <span class="f">(a + b)² = a² + b²</span></div><div>c) <span class="f">2³ + 2³ = 2⁴</span></div>
<div>d) <span class="f">x² + x³ = x⁵</span></div><div>e) <span class="f">(−3)² = −3²</span></div><div>f) <span class="f">a⁻² = −a²</span></div>
</div><div class="space"></div><div class="space"></div></li>

<li><b>Zehnerpotenzen.</b> Berechne und gib in wissenschaftlicher Schreibweise an.
<div class="cols"><div>a) <span class="f">(3 · 10⁴) · (2 · 10⁻⁶)</span></div><div>b) <span class="f">(8 · 10⁵) : (4 · 10²)</span></div></div>
<div class="space"></div></li>

<li><b>Mix-Aufgabe (Klassenarbeits-Niveau).</b>
<ol class="sub">
<li>Eine Gerade geht durch P(−2|−1) und Q(2|7). Bestimme ihre Gleichung und ihre Nullstelle.</li>
<li>Bestimme Scheitelpunkt und Nullstellen von f(x) = −x² + 4x + 5 und gib alle drei Darstellungsformen an.</li>
</ol>
<div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div><div class="space"></div></li>
</ol>
</div>
"""

# ---------------------------------------------------------------- LÖSUNGEN
loes = f"""
<div class="page">
<h1>Lösungen <small>Erst selbst rechnen, dann vergleichen!</small></h1>
<h2 class="lin">Blatt 1 · Lineare Funktionen</h2>
<div class="cols" style="align-items:start">
<div class="sol">
<b>1)</b> Graphen siehe rechts:<br>
f: Start (0|−3), 1 rechts 2 hoch<br>
g: Start (0|2), 2 rechts 1 runter<br>
h: Start (0|−1), 4 rechts 3 hoch<br>
k: Start (0|4), 1 rechts 1 runter<br>
l: waagerechte Gerade bei y = −3<br><br>
<b>2)</b> f(x) = 2x − 1 &nbsp;·&nbsp; g(x) = −⅓x + 3 &nbsp;·&nbsp; h(x) = ½x − 3<br><br>
<b>3)</b> a) m = 4/2 = 2; 5 = 2 + b → <b>y = 2x + 3</b><br>
b) m = −8/4 = −2; 4 = 4 + b → <b>y = −2x</b><br>
c) m = 2/4 = ½; b = −1 → <b>y = ½x − 1</b><br>
d) m = 4/6 = ⅔; 1 = −2 + b → <b>y = ⅔x + 3</b><br><br>
<b>4)</b> a) 1 = 6 + b → <b>y = 3x − 5</b><br>
b) −1 = −2 + b → <b>y = −½x + 1</b><br>
c) m = 4; 3 = −4 + b → <b>y = 4x + 7</b><br><br>
<b>5)</b> a) −2x + 6 = 0 → <b>x = 3</b><br>
b) f(5) = −4 → P liegt drauf; f(−1) = 8 ≠ 7 → Q nicht.<br><br>
<b>6)</b> a) <b>f(x) = 0,1x + 5</b> &nbsp; b) f(120) = <b>17 €</b> &nbsp; c) 0,1x + 5 = 25 → <b>x = 200 min</b>
</div>
<div>{plot(-6, 6, -6, 6, u=16, funcs=[(lambda x: 2*x-3, '#1f6fb2', 'f', 4.1), (lambda x: -x/2+2, '#b5482f', 'g', -5.5), (lambda x: 0.75*x-1, '#2e8a57', 'h', 5.0), (lambda x: -x+4, '#8a3fb2', 'k', -1.8), (lambda x: -3, '#555', 'l', -5.6)])}</div>
</div>

<h2 class="quad">Blatt 2 · Quadratische Funktionen</h2>
<div class="cols sol">
<div>
<b>1)</b> a) S(2|1), oben, Normalparabel &nbsp; b) S(−3|4), unten, gestreckt &nbsp; c) S(0|−3), oben, gestaucht<br>
<b>2)</b> a) x² − 4x + 5 &nbsp; b) −2x² − 12x − 14 &nbsp; c) 3x² − 6x − 2<br>
<b>3)</b> a) (x + 2)² − 3, S(−2|−3)<br>
b) (x − 5)² − 5, S(5|−5)<br>
c) 2(x² − 4x) + 3 = 2[(x−2)² − 4] + 3 = 2(x − 2)² − 5, S(2|−5)<br>
d) −(x² − 6x) − 4 = −[(x−3)² − 9] − 4 = −(x − 3)² + 5, S(3|5)<br>
<b>4)</b> a) 3,5 ± 1,5 → x = 2; 5 &nbsp; b) −1 ± 3 → x = 2; −4<br>
c) :2 → x² − 4x − 5 = 0 → 2 ± 3 → x = 5; −1<br>
d) x = ±3 &nbsp; e) 3x(x + 4) = 0 → x = 0; −4<br>
f) Wurzel: 1 − 5 &lt; 0 → <b>keine</b> Nullstelle<br>
g) 3 ± √0 → x = 3 (doppelt) &nbsp; h) x − 1 = ±2 → x = 3; −1
</div>
<div>
<b>5)</b> a) Nullstellen 1 und −3; 2(x² + 2x − 3) = <b>2x² + 4x − 6</b>;<br>
Mitte: x = −1, f(−1) = −8 → <b>S(−1|−8)</b><br>
b) 0,5 ± 2,5 → x = 3; −2 → <b>(x − 3)(x + 2)</b><br>
<b>6)</b> a) (0|−3) &nbsp; b) (x − 1)² − 4, S(1|−4)<br>
c) 1 ± 2 → x = 3; −1 → (x − 3)(x + 1) &nbsp; d) Graph siehe unten<br>
<b>7)</b> f: S(−1|−4), NS −3 und 1<br>
f(x) = (x + 1)² − 4 = (x + 3)(x − 1)<br>
g: S(2|2), NS 0 und 4<br>
g(x) = −½(x − 2)² + 2 = −½x(x − 4)
<div class="center">{plot(-3, 5, -5, 4, u=12, funcs=[(lambda x: x*x-2*x-3, '#b5482f', 'f', 3.6)], points=[(1,-4,'S','#b5482f'),(-1,0,'','#b5482f'),(3,0,'','#b5482f')])}</div>
</div>
</div>

<h2 class="pot">Blatt 3 · Potenzgesetze</h2>
<div class="cols sol">
<div>
<b>1)</b> a) a⁸ b) x⁴ c) y⁸ d) 10³ = 1000 e) 3⁴ = 81 f) 1 g) b² h) 8a⁶<br>
<b>2)</b> a) 1/8 b) 1/100 = 0,01 c) x⁻⁴ d) x<sup>1/2</sup> e) a<sup>2/3</sup> f) 4 g) 4 h) 1/3<br>
<b>3)</b> a) 9x⁴y² · x⁻³ = <b>9xy²</b> &nbsp; b) a²b⁻⁵ = <b>a²/b⁵</b><br>
c) x⁶⁻⁴⁻¹ = <b>x</b> &nbsp; d) 2⁻²a² = <b>a²/4</b> &nbsp; e) <b>3x³/y</b> &nbsp; f) <b>x²</b>
</div>
<div>
<b>4)</b> a) falsch: a⁵ &nbsp; b) falsch: a² + 2ab + b² &nbsp; c) <b>richtig</b> (8 + 8 = 16)<br>
d) falsch: nicht zusammenfassbar &nbsp; e) falsch: 9 ≠ −9 &nbsp; f) falsch: 1/a²<br>
<b>5)</b> a) 6 · 10⁻² &nbsp; b) 2 · 10³<br>
<b>6)</b> a) m = 8/4 = 2; −1 = −4 + b → y = 2x + 3; Nullstelle x = −1,5<br>
b) −(x² − 4x) + 5 = −[(x−2)² − 4] + 5 = <b>−(x − 2)² + 9</b>, S(2|9)<br>
(x − 2)² = 9 → x = 5; −1 → <b>−(x − 5)(x + 1)</b>
</div>
</div>
</div>
"""

# ================================================================ ÜBUNGSSET 2
def sp(n):
    return '<div class="space"></div>' * n


blatt4 = f"""
<div class="page lin">
{head('Blatt 4 · Lineare Funktionen', 'lin')}
<ol class="tasks">
<li><b>Zeichnen.</b> Zeichne die Graphen mit Steigungsdreieck.
<div class="cols" style="align-items:start">
<ol class="sub">
<li><span class="f">f(x) = x + 2</span></li>
<li><span class="f">g(x) = −2x + 3</span></li>
<li><span class="f">h(x) = {fr('1','3')}x − 2</span></li>
<li><span class="f">k(x) = −{fr('3','4')}x + 1</span></li>
<li><span class="f">l(x) = {fr('1','2')}x</span></li>
</ol>
<div>{blank}</div>
</div></li>

<li><b>Ablesen.</b> Bestimme die Funktionsgleichungen der drei Geraden.
<div class="cols" style="align-items:center">
<div>{plot(-6, 6, -5, 6, u=21, funcs=[(lambda x: -2*x+4, '#1f6fb2', 'f', 0.4), (lambda x: 0.75*x-2, '#b5482f', 'g', 4.6), (lambda x: 2, '#2e8a57', 'h', -5.6)])}</div>
<div>f(x) = ______________________<br><br>g(x) = ______________________<br><br>h(x) = ______________________<br><br>
<span class="small">Tipp: Eine waagerechte Gerade hat die Steigung m = 0.</span></div>
</div></li>
</ol>
</div>

<div class="page lin">
<ol class="tasks" start="3">
<li><b>Gerade durch zwei Punkte.</b> Bestimme die Funktionsgleichung.
<div class="cols"><ol class="sub">
<li>A(2|3), B(4|7)</li><li>A(−1|5), B(2|−1)</li></ol>
<ol class="sub" start="3"><li>A(0|4), B(6|1)</li><li>A(−4|−1), B(4|5)</li></ol></div>
{sp(6)}</li>

<li><b>Ein Punkt und Steigung.</b> Bestimme die Funktionsgleichung.
<ol class="sub">
<li>Steigung m = −2, Punkt P(3|1)</li>
<li>Steigung m = {fr('2','3')}, Punkt P(6|5)</li>
<li>Die Gerade ist parallel zu y = −x + 5 und geht durch P(2|6).</li>
</ol>
{sp(4)}</li>

<li><b>Nullstellen & Punktprobe.</b>
<ol class="sub">
<li>Berechne die Nullstellen von <span class="f">f(x) = 3x − 12</span>, <span class="f">g(x) = −{fr('1','2')}x + 3</span> und <span class="f">h(x) = 4x + 2</span>.</li>
<li>Prüfe, ob P(2|−6) und Q(5|2) auf dem Graphen von f liegen.</li>
</ol>
{sp(4)}</li>
</ol>
</div>
"""

blatt5 = f"""
<div class="page quad">
{head('Blatt 5 · Scheitel & Nullstellen', 'quad')}
<div class="box key" style="margin-top:0">
<b>Scheitelpunktform</b> <span class="f">f(x) = a(x − d)² + e</span> → Scheitelpunkt <b>S(d|e)</b>
&nbsp;&nbsp;|&nbsp;&nbsp;
<b>Linearfaktorform</b> <span class="f">f(x) = a(x − x₁)(x − x₂)</span> → Nullstellen <b>x₁</b> und <b>x₂</b><br>
<span class="small">Achtung Vorzeichen: (x <b>+</b> 3) gehört zu <b>−3</b>, (x <b>−</b> 3) gehört zu <b>+3</b>. Ein einzelnes x (ohne Klammer) gehört zur Nullstelle <b>0</b>.</span>
</div>
<ol class="tasks">
<li><b>Scheitelpunkt ablesen.</b> Gib den Scheitelpunkt S an.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">(x − 4)² + 2</span></div><div>b) <span class="f">(x + 1)² − 5</span></div>
<div>c) <span class="f">−(x − 3)² + 7</span></div><div>d) <span class="f">2(x + 5)² − 1</span></div>
<div>e) <span class="f">x² + 6</span></div><div>f) <span class="f">−0,5(x − 2)²</span></div>
<div>g) <span class="f">3(x + 2,5)² − 4</span></div><div>h) <span class="f">−(x + 4)² − 3</span></div>
</div>{sp(2)}</li>

<li><b>Nullstellen ablesen.</b> Gib die Nullstellen an.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">(x − 2)(x − 6)</span></div><div>b) <span class="f">(x + 3)(x − 1)</span></div>
<div>c) <span class="f">−(x + 4)(x + 2)</span></div><div>d) <span class="f">2(x − 5)(x + 5)</span></div>
<div>e) <span class="f">x(x − 7)</span></div><div>f) <span class="f">−3x(x + 1)</span></div>
<div>g) <span class="f">0,5(x − 1,5)(x + 2)</span></div><div>h) <span class="f">(x − 3)(x − 3)</span></div>
</div>{sp(2)}</li>

<li><b>Zuordnen.</b> Welche Gleichung gehört zu welchem Graphen? Begründe mit Scheitelpunkt oder Nullstellen. Zwei Gleichungen bleiben übrig.
<div class="cols" style="align-items:center">
<div>{plot(-6, 6, -5, 5, u=20, funcs=[(lambda x: (x-2)**2-4, '#b5482f', 'A', 4.5), (lambda x: -(x+1)*(x-3), '#1f6fb2', 'B', 2.2), (lambda x: (x+3)**2-1, '#2e8a57', 'C', -5.2)])}</div>
<div>
① <span class="f">f(x) = (x − 2)² − 4</span><br>
② <span class="f">f(x) = −(x + 1)(x − 3)</span><br>
③ <span class="f">f(x) = (x + 3)² − 1</span><br>
④ <span class="f">f(x) = (x + 2)² − 4</span><br>
⑤ <span class="f">f(x) = −(x − 1)(x + 3)</span><br><br>
A: ____ &nbsp;&nbsp; B: ____ &nbsp;&nbsp; C: ____
</div>
</div></li>

<li><b>Beide Formen gegeben.</b> Gib Scheitelpunkt und Nullstellen an und zeichne den Graphen.
<div class="cols" style="align-items:start">
<div>
a) <span class="f">f(x) = (x − 1)² − 4 = (x + 1)(x − 3)</span><br><br>
b) <span class="f">g(x) = −2(x + 2)² + 2 = −2(x + 3)(x + 1)</span><br><br>
<span class="small">Tipp: Erst S und die Nullstellen einzeichnen, dann die Parabel durch diese drei Punkte zeichnen.</span>
</div>
<div>{plot(-5, 4, -5, 4, u=19)}</div>
</div></li>
</ol>
</div>
"""

blatt6 = f"""
<div class="page quad">
{head('Blatt 6 · Die pq-Formel', 'quad')}
<div class="box key" style="margin-top:0">
<div class="cols" style="align-items:center;margin:0;grid-template-columns:1.1fr 1fr">
<div><span class="f big">x² + px + q = 0 &nbsp;⇒&nbsp; x = −{fr('p','2')} ± √(({fr('p','2')})² − q)</span></div>
<div class="small" style="color:#1d2430">
① Normalform herstellen: alles auf eine Seite, vor x² muss <b>1</b> stehen (sonst durch a teilen)<br>
② p und q <b>mit Vorzeichen</b> ablesen<br>
③ Einsetzen, erst den Teil unter der Wurzel ausrechnen<br>
④ Unter der Wurzel: &gt; 0 → 2 Lösungen · = 0 → 1 Lösung · &lt; 0 → keine</div>
</div></div>
<ol class="tasks">
<li><b>p und q bestimmen.</b> Gib p und q an (Vorzeichen!).
<div class="cols3">
<div>a) <span class="f">x² + 6x + 8 = 0</span></div><div>b) <span class="f">x² − 5x + 4 = 0</span></div><div>c) <span class="f">x² + 2x − 15 = 0</span></div>
<div>d) <span class="f">x² − x − 20 = 0</span></div><div>e) <span class="f">x² − 9x = 0</span></div><div>f) <span class="f">x² − 16 = 0</span></div>
</div>{sp(2)}</li>

<li><b>pq-Formel anwenden.</b> Löse die Gleichungen aus Aufgabe 1 a)–d) und zusätzlich:
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>e) <span class="f">x² − 10x + 25 = 0</span></div><div>f) <span class="f">x² + 4x + 7 = 0</span></div>
<div>g) <span class="f">x² − 8x + 12 = 0</span></div><div>h) <span class="f">x² + 3x − 28 = 0</span></div>
</div>{sp(9)}</li>

<li><b>Erst durch a teilen.</b> Bringe die Gleichung in Normalform und löse sie.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">2x² + 4x − 30 = 0</span></div><div>b) <span class="f">3x² − 18x + 15 = 0</span></div>
<div>c) <span class="f">−x² + 2x + 8 = 0</span></div><div>d) <span class="f">0,5x² + x − 12 = 0</span></div>
</div>{sp(5)}</li>
</ol>
</div>

<div class="page quad">
<ol class="tasks" start="4">
<li><b>Erst umstellen.</b> Bringe alles auf eine Seite (= 0) und löse dann mit der pq-Formel.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">x² + 4x = 12</span></div><div>b) <span class="f">x² = 3x + 10</span></div>
<div>c) <span class="f">x(x + 5) = 14</span></div><div>d) <span class="f">(x + 1)² = 4x + 4</span></div>
</div>{sp(6)}</li>

<li><b>Krumme Ergebnisse.</b> Löse und runde auf zwei Nachkommastellen.
<div class="cols3">
<div>a) <span class="f">x² + 4x + 1 = 0</span></div><div>b) <span class="f">x² − 6x + 4 = 0</span></div><div>c) <span class="f">x² + x − 1 = 0</span></div>
</div>{sp(4)}</li>

<li><b>Nullstellen von Funktionen.</b> Berechne die Nullstellen. Was bedeutet das Ergebnis jeweils für den Graphen?
<div class="cols3">
<div>a) <span class="f">f(x) = x² − 2x − 8</span></div><div>b) <span class="f">g(x) = x² + 6x + 9</span></div><div>c) <span class="f">h(x) = x² − 4x + 5</span></div>
</div>{sp(5)}</li>
</ol>
</div>
"""

blatt7 = f"""
<div class="page pot">
{head('Blatt 7 · Potenzgesetze', 'pot')}
<ol class="tasks">
<li><b>Vereinfache.</b>
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">x⁴ · x⁶</span></div><div>b) <span class="f">a⁹ : a⁴</span></div><div>c) <span class="f">(b³)³</span></div><div>d) <span class="f">5² · 4²</span></div>
<div>e) <span class="f">15³ : 5³</span></div><div>f) <span class="f">y⁻² · y⁶</span></div><div>g) <span class="f">(3x³)²</span></div><div>h) <span class="f">z⁵ · z⁻⁵</span></div>
</div>{sp(2)}</li>

<li><b>Negative und gebrochene Exponenten.</b> Schreibe als Bruch, Potenz oder berechne.
<div class="cols" style="grid-template-columns:repeat(4,1fr)">
<div>a) <span class="f">3⁻²</span></div><div>b) <span class="f">4<sup>3/2</sup></span></div><div>c) <span class="f">10⁻³</span></div><div>d) <span class="f">{fr('1','a³')}</span> als Potenz</div>
<div>e) <span class="f">∜x</span> als Potenz</div><div>f) <span class="f">25<sup>1/2</sup></span></div><div>g) <span class="f">27<sup>2/3</sup></span></div><div>h) <span class="f">16<sup>−1/4</sup></span></div>
</div>{sp(2)}</li>

<li><b>Vereinfache so weit wie möglich</b> (Ergebnis ohne negative Exponenten).
<div class="cols3">
<div>a) <span class="f">(2x³y)² · x⁻⁴</span></div>
<div>b) <span class="f">{fr('a⁵ b⁻¹','a³ b²')}</span></div>
<div>c) <span class="f">{fr('(x²)³ · x⁻⁵','x⁻²')}</span></div>
<div>d) <span class="f">(3a⁻²)⁻¹</span></div>
<div>e) <span class="f">{fr('8x⁶y²','4x³y⁵')}</span></div>
<div>f) <span class="f">x<sup>1/3</sup> · x<sup>5/3</sup></span></div>
</div>{sp(4)}</li>

<li><b>Richtig oder falsch?</b> Korrigiere die falschen Aussagen.
<div class="cols3">
<div>a) <span class="f">a³ · a⁴ = a⁷</span></div><div>b) <span class="f">(2a)² = 2a²</span></div><div>c) <span class="f">3² + 3² = 3⁴</span></div>
<div>d) <span class="f">x⁶ : x² = x³</span></div><div>e) <span class="f">(−2)⁴ = 16</span></div><div>f) <span class="f">a⁻¹ = {fr('1','a')}</span></div>
</div>{sp(2)}</li>

<li><b>Zehnerpotenzen.</b>
<div class="cols"><div>a) <span class="f">(4 · 10³) · (2 · 10⁵)</span></div><div>b) <span class="f">(9 · 10⁻²) : (3 · 10⁴)</span></div>
<div>c) 0,00045 in wissenschaftlicher Schreibweise</div><div>d) <span class="f">3,2 · 10⁶</span> als normale Zahl</div></div>
{sp(2)}</li>
</ol>
</div>
"""

loes2 = f"""
<div class="page">
<h1>Lösungen zu Blatt 4–7 <small>Erst selbst rechnen, dann vergleichen!</small></h1>
<h2 class="lin">Blatt 4 · Lineare Funktionen</h2>
<div class="cols" style="align-items:start">
<div class="sol">
<b>1)</b> Graphen siehe rechts:<br>
f: Start (0|2), 1 rechts 1 hoch<br>
g: Start (0|3), 1 rechts 2 runter<br>
h: Start (0|−2), 3 rechts 1 hoch<br>
k: Start (0|1), 4 rechts 3 runter<br>
l: Start (0|0), 2 rechts 1 hoch<br><br>
<b>2)</b> f(x) = −2x + 4 &nbsp;·&nbsp; g(x) = ¾x − 2 &nbsp;·&nbsp; h(x) = 2<br><br>
<b>3)</b> a) m = 4/2 = 2; 3 = 4 + b → <b>y = 2x − 1</b><br>
b) m = −6/3 = −2; 5 = 2 + b → <b>y = −2x + 3</b><br>
c) m = −3/6 = −½; b = 4 → <b>y = −½x + 4</b><br>
d) m = 6/8 = ¾; −1 = −3 + b → <b>y = ¾x + 2</b><br><br>
<b>4)</b> a) 1 = −6 + b → <b>y = −2x + 7</b><br>
b) 5 = 4 + b → <b>y = ⅔x + 1</b><br>
c) m = −1; 6 = −2 + b → <b>y = −x + 8</b><br><br>
<b>5)</b> a) f: x = 4 &nbsp; g: x = 6 &nbsp; h: x = −0,5<br>
b) f(2) = −6 → P liegt drauf; f(5) = 3 ≠ 2 → Q nicht.
</div>
<div>{plot(-6, 6, -6, 6, u=16, funcs=[(lambda x: x+2, '#1f6fb2', 'f', 3.4), (lambda x: -2*x+3, '#b5482f', 'g', -1.2), (lambda x: x/3-2, '#2e8a57', 'h', 4.4), (lambda x: -0.75*x+1, '#8a3fb2', 'k', -5.6), (lambda x: x/2, '#555', 'l', 4.8)])}</div>
</div>

<h2 class="quad">Blatt 5 · Scheitelpunkt & Nullstellen</h2>
<div class="cols sol">
<div>
<b>1)</b> a) S(4|2) b) S(−1|−5) c) S(3|7) d) S(−5|−1)<br>
e) S(0|6) f) S(2|0) g) S(−2,5|−4) h) S(−4|−3)<br>
<b>2)</b> a) 2; 6 &nbsp; b) −3; 1 &nbsp; c) −4; −2 &nbsp; d) 5; −5<br>
e) 0; 7 &nbsp; f) 0; −1 &nbsp; g) 1,5; −2 &nbsp; h) 3 (doppelt)<br>
</div>
<div>
<b>3)</b> A → ① (S(2|−4)) &nbsp; B → ② (NS −1; 3) &nbsp; C → ③ (S(−3|−1))<br>
<span class="small">④ hätte S(−2|−4), ⑤ die NS 1 und −3 – passt zu keinem Graphen.</span><br>
<b>4)</b> a) S(1|−4), NS −1; 3 &nbsp; b) S(−2|2), NS −3; −1
<div class="center">{plot(-5, 4, -5, 4, u=12, funcs=[(lambda x: (x-1)**2-4, '#b5482f', 'f', 2.6), (lambda x: -2*(x+2)**2+2, '#1f6fb2', 'g', -3.6)], points=[(1,-4,'','#b5482f'),(-1,0,'','#b5482f'),(3,0,'','#b5482f'),(-2,2,'','#1f6fb2'),(-3,0,'','#1f6fb2')])}</div>
</div>
</div>
</div>

<div class="page">
<h2 class="quad">Blatt 6 · pq-Formel</h2>
<div class="cols sol">
<div>
<b>1)</b> a) p = 6, q = 8 &nbsp; b) p = −5, q = 4 &nbsp; c) p = 2, q = −15<br>
d) p = −1, q = −20 &nbsp; e) p = −9, q = 0 &nbsp; f) p = 0, q = −16<br>
<b>2)</b> a) −3 ± √(9 − 8) = −3 ± 1 → <b>x = −2; −4</b><br>
b) 2,5 ± √(6,25 − 4) = 2,5 ± 1,5 → <b>x = 4; 1</b><br>
c) −1 ± √(1 + 15) = −1 ± 4 → <b>x = 3; −5</b><br>
d) 0,5 ± √(0,25 + 20) = 0,5 ± 4,5 → <b>x = 5; −4</b><br>
e) 5 ± √(25 − 25) = 5 ± 0 → <b>x = 5</b> (eine Lösung)<br>
f) −2 ± √(4 − 7) → Wurzel aus −3 → <b>keine Lösung</b><br>
g) 4 ± √(16 − 12) = 4 ± 2 → <b>x = 6; 2</b><br>
h) −1,5 ± √(2,25 + 28) = −1,5 ± 5,5 → <b>x = 4; −7</b><br>
<b>3)</b> a) :2 → x² + 2x − 15 = 0 → <b>x = 3; −5</b><br>
b) :3 → x² − 6x + 5 = 0 → 3 ± 2 → <b>x = 5; 1</b><br>
c) :(−1) → x² − 2x − 8 = 0 → 1 ± 3 → <b>x = 4; −2</b><br>
d) :0,5 (also ·2) → x² + 2x − 24 = 0 → −1 ± 5 → <b>x = 4; −6</b>
</div>
<div>
<b>4)</b> a) x² + 4x − 12 = 0 → −2 ± 4 → <b>x = 2; −6</b><br>
b) x² − 3x − 10 = 0 → 1,5 ± 3,5 → <b>x = 5; −2</b><br>
c) x² + 5x − 14 = 0 → −2,5 ± 4,5 → <b>x = 2; −7</b><br>
d) x² + 2x + 1 = 4x + 4 → x² − 2x − 3 = 0 → 1 ± 2 → <b>x = 3; −1</b><br>
<b>5)</b> a) −2 ± √3 → <b>x ≈ −0,27; −3,73</b><br>
b) 3 ± √5 → <b>x ≈ 5,24; 0,76</b><br>
c) −0,5 ± √1,25 → <b>x ≈ 0,62; −1,62</b><br>
<b>6)</b> a) 1 ± 3 → <b>x = 4; −2</b> → schneidet die x-Achse zweimal<br>
b) −3 ± 0 → <b>x = −3</b> → berührt die x-Achse (Scheitel liegt darauf)<br>
c) 2 ± √(4 − 5) → <b>keine</b> → Parabel liegt ganz über der x-Achse
</div>
</div>

<h2 class="pot">Blatt 7 · Potenzgesetze</h2>
<div class="cols sol">
<div>
<b>1)</b> a) x¹⁰ b) a⁵ c) b⁹ d) 20² = 400 e) 3³ = 27 f) y⁴ g) 9x⁶ h) z⁰ = 1<br>
<b>2)</b> a) 1/9 b) (√4)³ = 8 c) 1/1000 = 0,001 d) a⁻³ e) x<sup>1/4</sup> f) 5 g) (∛27)² = 9 h) 1/2<br>
<b>3)</b> a) 4x⁶y² · x⁻⁴ = <b>4x²y²</b> &nbsp; b) a²b⁻³ = <b>a²/b³</b><br>
c) x⁶⁻⁵⁻⁽⁻²⁾ = <b>x³</b> &nbsp; d) 3⁻¹a² = <b>a²/3</b> &nbsp; e) <b>2x³/y³</b> &nbsp; f) <b>x²</b>
</div>
<div>
<b>4)</b> a) <b>richtig</b> &nbsp; b) falsch: 4a² &nbsp; c) falsch: 9 + 9 = 18 = 2·3², aber 3⁴ = 81<br>
d) falsch: x⁴ &nbsp; e) <b>richtig</b> &nbsp; f) <b>richtig</b><br>
<b>5)</b> a) 8 · 10⁸ &nbsp; b) 3 · 10⁻⁶ &nbsp; c) 4,5 · 10⁻⁴ &nbsp; d) 3 200 000
</div>
</div>
</div>
"""

files = {
    'Lernflyer.html': doc('Lernflyer Mathe', flyer),
    'Aufgabenblaetter.html': doc('Aufgabenblätter', blatt1 + blatt2 + blatt3),
    'Loesungen.html': doc('Lösungen', loes),
    'Aufgabenblaetter_2.html': doc('Aufgabenblätter 4–7', blatt4 + blatt5 + blatt6 + blatt7),
    'Loesungen_2.html': doc('Lösungen 4–7', loes2),
}
for name, html in files.items():
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as fh:
        fh.write(html)
print('ok')
