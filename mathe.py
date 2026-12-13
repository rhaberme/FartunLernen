"""Hilfsfunktionen: LaTeX-Formatierung, Plots und Aufgabengeneratoren."""
import math
import random
from fractions import Fraction as F

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLAU, ROT, GRUEN, LILA = "#1f6fb2", "#b5482f", "#2e8a57", "#8a3fb2"


# ------------------------------------------------------------------ Formatierung
def ftex(q):
    """Zahl (int/Fraction) als LaTeX."""
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def ftxt(q):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def poly_tex(*terms):
    """terms: (koeffizient, 'x^2'|'x'|'') -> z.B. 2x^2 - 3x + 1"""
    parts = []
    for c, v in terms:
        c = F(c)
        if c == 0:
            continue
        sign = "-" if c < 0 else ("+" if parts else "")
        a = abs(c)
        num = "" if (v and a == 1) else ftex(a)
        parts.append(f"{sign} {num}{v}".strip())
    return " ".join(parts) if parts else "0"


def lin_tex(m, b):
    return poly_tex((m, "x"), (b, ""))


def lin_factor(r):
    """(x - r) als LaTeX"""
    r = F(r)
    if r == 0:
        return "x"
    return f"(x - {ftex(r)})" if r > 0 else f"(x + {ftex(-r)})"


def a_prefix(a):
    a = F(a)
    return "" if a == 1 else "-" if a == -1 else ftex(a)


def spf_tex(a, d, e):
    d, e = F(d), F(e)
    inner = "x^2" if d == 0 else f"{lin_factor(d)}^2"
    s = a_prefix(a) + inner
    if e > 0:
        s += f" + {ftex(e)}"
    elif e < 0:
        s += f" - {ftex(-e)}"
    return s


def fact_tex(a, x1, x2):
    f1, f2 = lin_factor(x1), lin_factor(x2)
    if f1 == "x":
        f1, f2 = f2, f1
    if f2 == "x" and f1 != "x":
        return a_prefix(a) + "x" + f1
    if x1 == x2:
        return a_prefix(a) + f"{lin_factor(x1)}^2"
    return a_prefix(a) + f1 + f2


def parse(s):
    """'1/2', '0,5', '-3', '−3' -> Fraction (oder None)."""
    if s is None:
        return None
    s = s.strip().replace("−", "-").replace(",", ".").replace(" ", "")
    if not s:
        return None
    try:
        if "/" in s:
            n, d = s.split("/")
            return F(F(n), F(d))
        return F(s).limit_denominator(1000)
    except (ValueError, ZeroDivisionError):
        return None


# ------------------------------------------------------------------ Plots
def koordinatensystem(xr=(-6, 6), yr=(-6, 6), size=(4.6, 4.6)):
    fig, ax = plt.subplots(figsize=size, dpi=110)
    ax.set_xlim(*xr)
    ax.set_ylim(*yr)
    ax.set_xticks(range(xr[0], xr[1] + 1))
    ax.set_yticks(range(yr[0], yr[1] + 1))
    ax.grid(True, color="#d5dde6", lw=0.7)
    ax.set_aspect("equal")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.tick_params(labelsize=7, colors="#555")
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, ms=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, ms=5)
    # Nullbeschriftung entfernen
    ax.set_xticklabels(["" if t == 0 else t for t in range(xr[0], xr[1] + 1)])
    ax.set_yticklabels(["" if t == 0 else t for t in range(yr[0], yr[1] + 1)])
    fig.tight_layout()
    return fig, ax


def kurve(ax, f, color=BLAU, label=None, xr=None):
    x0, x1 = xr or ax.get_xlim()
    n = 400
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    ax.plot(xs, [f(x) for x in xs], color=color, lw=2.2, label=label)


# ------------------------------------------------------------------ Themen & Auswahlfelder
VERLAUF, SYMMETRIE, NULLSTELLEN, LINEARFAKTOR, LAGE = THEMEN = [
    "Globaler Verlauf", "Symmetrie", "Nullstellen & y-Achsenabschnitt", "Linearfaktordarstellung", "Gegenseitige Lage"]

UNENDLICH = ["+∞", "−∞"]
GERADE = ["gerade", "ungerade"]
VORZEICHEN = ["positiv", "negativ"]
WEGE = ["links oben → rechts oben", "links unten → rechts unten",
        "links unten → rechts oben", "links oben → rechts unten"]
SYM = ["achsensymmetrisch zur y-Achse", "punktsymmetrisch zum Ursprung", "keine Symmetrie"]
ANZAHL = ["2 Nullstellen", "1 Nullstelle (doppelt)", "keine Nullstelle"]
PUNKTE = ["2 Schnittpunkte", "1 Berührpunkt", "kein gemeinsamer Punkt"]


def _nz(lo, hi):
    return random.choice([k for k in range(lo, hi + 1) if k != 0])


def plus(c):
    """Zahl als Summand: 3 -> '+ 3', -3 -> '- 3'"""
    return f"{'-' if F(c) < 0 else '+'} {ftex(abs(F(c)))}"


def kl(c):
    """Negative Zahlen in Klammern"""
    return f"({ftex(c)})" if F(c) < 0 else ftex(c)


def ptex(terme):
    """terme: [(koeffizient, exponent), ...] in genau dieser Reihenfolge"""
    return poly_tex(*[(c, "" if n == 0 else "x" if n == 1 else f"x^{{{n}}}") for c, n in terme])


def quad_tex(a, b, c):
    return ptex([(a, 2), (b, 1), (c, 0)])


def wege(a, n):
    """Globaler Verlauf von a*x^n: (Text, Grenzwert links, Grenzwert rechts)"""
    rechts = a > 0
    links = rechts if n % 2 == 0 else not rechts
    i = {(True, True): 0, (False, False): 1, (False, True): 2, (True, False): 3}[links, rechts]
    return WEGE[i], UNENDLICH[0 if links else 1], UNENDLICH[0 if rechts else 1]


def symmetrie(exponenten):
    reste = {n % 2 for n in exponenten}
    return SYM[2] if len(reste) == 2 else SYM[0] if reste == {0} else SYM[1]


def pruefe(auf, werte):
    """Vergleicht Eingaben mit der Lösung -> Liste der falschen Feldnamen (leer = alles richtig).
    auf['tausch'] = (indexblock, indexblock): diese Blöcke dürfen vertauscht sein (x₁/x₂ oder S₁/S₂)."""
    def falsch(w):
        return [feld[0].rstrip(" =") for feld, x in zip(auf["felder"], w) if feld[1] != x]
    varianten = [list(werte)]
    if auf.get("tausch"):
        getauscht = list(werte)
        for i, j in zip(*auf["tausch"]):
            getauscht[i], getauscht[j] = getauscht[j], getauscht[i]
        varianten.append(getauscht)
    return min((falsch(w) for w in varianten), key=len)


def loese(a, b, c):
    """Löst ax² + bx + c = 0 auf dem schnellsten Weg -> (Lösungen, Rechenweg). Nur für rationale Wurzeln."""
    a, b, c = F(a), F(b), F(c)
    if c == 0 and b != 0:
        x2 = -b / a
        innen = ptex([(a, 1), (b, 0)])
        return sorted([F(0), x2]), (f"**Kein c ⇒ x ausklammern:** $x\\left({innen}\\right) = 0$\n\n"
                                    f"Nullprodukt: $x = 0$ oder ${innen} = 0 \\Rightarrow x = {ftex(x2)}$\n\n")
    if b == 0:
        k = -c / a
        w = F(math.isqrt(abs(k.numerator)), math.isqrt(k.denominator))
        weg = f"**Kein bx ⇒ umformen:** $x^2 = {ftex(k)}$\n\n"
        if k < 0:
            return [], weg + "Negative Zahl ⇒ **keine** Lösung\n\n"
        return sorted([-w, w]), weg + f"Wurzel ziehen: $x = {'0' if w == 0 else f'\\pm {ftex(w)}'}$\n\n"
    p, q = b / a, c / a
    weg = "" if a == 1 else f"**Durch {kl(a).replace('\\frac{1}{2}', '½')} teilen:** ${quad_tex(1, p, q)} = 0$\n\n"
    d = (p / 2) ** 2 - q
    weg += (f"**pq-Formel** mit $p = {ftex(p)}$ und $q = {ftex(q)}$:\n\n"
            f"$x = {ftex(-p / 2)} \\pm \\sqrt{{{ftex((p / 2) ** 2)} - {kl(q)}}} = {ftex(-p / 2)} \\pm \\sqrt{{{ftex(d)}}}")
    if d < 0:
        return [], weg + "$\n\n$D < 0$ ⇒ **keine** Lösung\n\n"
    w = F(math.isqrt(d.numerator), math.isqrt(d.denominator))
    return sorted([-p / 2 - w, -p / 2 + w]), weg + f" = {ftex(-p / 2)} \\pm {ftex(w)}$\n\n"


def _xx(x1, x2):
    lo, hi = sorted((F(x1), F(x2)))
    return [("x₁ =", lo), ("x₂ =", hi)]


def _zwei(lo=-6, hi=6):
    x1, x2 = random.sample(range(lo, hi + 1), 2)
    return min(x1, x2), max(x1, x2)


# ------------------------------------------------------------------ Aufgaben
# Jede Aufgabe: dict(text, felder, loesung=markdown, plot=fn|None, tausch=(block, block)|None)
# Feld: (label, zahl) für ein Eingabefeld oder (label, text, optionen) für eine Auswahl.

def _polynom(grad, terme=3):
    """Zufälliges Polynom mit gemischter Reihenfolge der Terme"""
    exps = [grad] + random.sample(range(grad), min(terme - 1, grad))
    t = [(_nz(-6, 6), n) for n in exps]
    random.shuffle(t)
    return t


def _leit(t):
    return max(t, key=lambda cn: cn[1])


# ---------------------------------------------- Globaler Verlauf
# Grad -> (Funktion, Formel); alle mit positivem Leitkoeffizienten und gut sichtbaren Kurven
FORMEN = {
    1: (lambda x: x, "x"),
    2: (lambda x: 0.5 * x ** 2 - 2, r"0{,}5x^2 - 2"),
    3: (lambda x: 0.25 * x ** 3 - 2 * x, r"0{,}25x^3 - 2x"),
    4: (lambda x: 0.125 * x ** 4 - 1.5 * x ** 2 + 1, r"0{,}125x^4 - 1{,}5x^2 + 1"),
    5: (lambda x: 0.05 * x ** 5 - 0.6 * x ** 3 + 1.2 * x, r"0{,}05x^5 - 0{,}6x^3 + 1{,}2x"),
    6: (lambda x: 0.02 * x ** 6 - 0.2 * x ** 4 + 2, r"0{,}02x^6 - 0{,}2x^4 + 2"),
}


def v_kennzahlen():
    t = _polynom(random.randint(3, 7))
    a, n = _leit(t)
    c = next((k for k, e in t if e == 0), 0)
    loes = (f"Höchste Potenz suchen (steht nicht immer vorne): ${ptex([(a, n)])}$\n\n"
            f"⇒ **Grad** {n}, **Leitkoeffizient** {a}\n\n"
            f"**y-Achsenabschnitt** = Zahl ohne x: {c}" + ("" if c else " (es gibt keine, also 0)"))
    return dict(text=f"Gegeben ist $f(x) = {ptex(t)}$. Bestimme Grad, Leitkoeffizient und y-Achsenabschnitt.",
                felder=[("Grad =", F(n)), ("Leitkoeffizient =", F(a)), ("y-Achsenabschnitt =", F(c))], loesung=loes)


def _verlauf_loesung(a, n):
    weg, li, re = wege(a, n)
    return (f"Wichtigster Term: ${ptex([(a, n)])}$\n\n"
            f"Grad {n} ist **{GERADE[n % 2]}**, Leitkoeffizient {a} ist **{VORZEICHEN[a < 0]}** ⇒ **{weg}**\n\n"
            f"Für $x \\to -\\infty$ geht f(x) gegen **{li}**, für $x \\to +\\infty$ gegen **{re}**.")


def v_verlauf():
    t = _polynom(random.randint(2, 7))
    a, n = _leit(t)
    _, li, re = wege(a, n)
    return dict(text=f"Wie verläuft $f(x) = {ptex(t)}$?",
                felder=[("x → −∞: f(x) geht gegen", li, UNENDLICH), ("x → +∞: f(x) geht gegen", re, UNENDLICH)],
                loesung=_verlauf_loesung(a, n))


def v_graph():
    n, s = random.randint(2, 6), random.choice([1, -1])
    k, hoch = random.choice([0.8, 1, 1.2]), random.choice([-1, 0, 1])
    fn = FORMEN[n][0]

    def plot():
        fig, ax = koordinatensystem(xr=(-5, 5), yr=(-5, 5))
        kurve(ax, lambda x: s * k * fn(x) + hoch, color=LILA)
        return fig

    weg = wege(s, n)[0]
    loes = (f"Der Graph verläuft **{weg}**.\n\n"
            f"- Beide Enden in {'dieselbe Richtung ⇒ Grad **gerade**' if n % 2 == 0 else 'verschiedene Richtungen ⇒ Grad **ungerade**'}\n"
            f"- Rechts geht es nach {'oben ⇒ Leitkoeffizient **positiv**' if s > 0 else 'unten ⇒ Leitkoeffizient **negativ**'}")
    return dict(text="Was verrät der Verlauf über die Funktion?",
                felder=[("Der Grad ist", GERADE[n % 2], GERADE), ("Der Leitkoeffizient ist", VORZEICHEN[s < 0], VORZEICHEN)],
                loesung=loes, plot=plot)


def l_grad():
    t = sorted(_polynom(random.randint(2, 6)), key=lambda cn: -cn[1])
    a, n = t[0]
    loes = (f"Die höchste Hochzahl ist **{n}** ⇒ Grad {n}. Das ist eine **{GERADE[n % 2]}** Zahl.\n\n"
            f"Die Zahl davor ist **{a}** (das Vorzeichen gehört dazu).")
    return dict(text=f"Schau auf die höchste Hochzahl: $f(x) = {ptex(t)}$",
                felder=[("Höchste Hochzahl (Grad) =", F(n)), ("Zahl davor (Leitkoeffizient) =", F(a)),
                        ("Der Grad ist", GERADE[n % 2], GERADE)], loesung=loes)


def l_verlauf():
    a, n = _nz(-5, 5), random.randint(1, 6)
    return dict(text=f"Wie verläuft $f(x) = {ptex([(a, n)])}$?", felder=[("Verlauf", wege(a, n)[0], WEGE)],
                loesung=_verlauf_loesung(a, n))


# ---------------------------------------------- Symmetrie
def _sym_polynom(terme=3):
    art = random.choice(SYM)
    if art == SYM[2]:
        exps = [random.choice([0, 2, 4, 6]), random.choice([1, 3, 5])]
        rest = [n for n in range(7) if n not in exps]
        exps += random.sample(rest, terme - 2)
    else:
        exps = random.sample([0, 2, 4, 6] if art == SYM[0] else [1, 3, 5, 7], random.randint(2, terme))
    t = [(_nz(-5, 5), n) for n in exps]
    random.shuffle(t)
    return t


def _sym_loesung(t):
    exps = sorted({n for _, n in t}, reverse=True)
    s = symmetrie(exps)
    art = {SYM[0]: "alle gerade", SYM[1]: "alle ungerade", SYM[2]: "gemischt"}[s]
    hinweis = ""
    if 0 in exps:
        hinweis += "\n\nDie Zahl ohne x zählt als $x^0$, und **0 ist gerade**."
    if 1 in exps:
        hinweis += "\n\nEin einzelnes x ist $x^1$, also **ungerade**."
    return f"Exponenten: {', '.join(map(str, exps))} ⇒ **{art}** ⇒ **{s}**" + hinweis


def s_exponenten():
    t = _sym_polynom()
    return dict(text=f"Welche Symmetrie hat $f(x) = {ptex(t)}$?",
                felder=[("Symmetrie", symmetrie(n for _, n in t), SYM)], loesung=_sym_loesung(t))


def s_klammer():
    k = _nz(-5, 5)
    vorne, innen = random.choice([(1, 2), (2, 2), (1, 1), (3, 2), (2, 1), (1, 3)])
    t = [(1, vorne + innen), (k, vorne)]
    v = ptex([(1, vorne)])
    return dict(text=f"Welche Symmetrie hat $f(x) = {v}\\left({ptex([(1, innen), (k, 0)])}\\right)$?",
                felder=[("Symmetrie", symmetrie(n for _, n in t), SYM)],
                loesung=f"**Erst ausmultiplizieren:** $f(x) = {ptex(t)}$\n\n" + _sym_loesung(t))


def s_minus_x():
    n1, n2 = random.choice([(4, 2), (3, 1), (3, 2), (2, 1), (5, 3), (4, 1)])
    a, b = _nz(-5, 5), _nz(-6, 6)
    a2, b2 = a * (-1) ** n1, b * (-1) ** n2
    s = symmetrie((n1, n2))
    v1, v2 = ptex([(1, n1)]), ptex([(1, n2)])
    hoch = {1: "", 2: "²", 3: "³", 4: "⁴", 5: "⁵"}
    schluss = {SYM[0]: "$f(-x) = f(x)$", SYM[1]: "$f(-x) = -f(x)$", SYM[2]: "weder $f(x)$ noch $-f(x)$"}[s]
    loes = (f"−x einsetzen: $f(-x) = {ftex(a)} \\cdot (-x)^{{{n1}}} {plus(b)} \\cdot (-x)^{{{n2}}}$\n\n"
            f"Gerade Hochzahl: Minus verschwindet. Ungerade Hochzahl: Minus bleibt.\n\n"
            f"$f(-x) = {ptex([(a2, n1), (b2, n2)])}$\n\nDas ist {schluss} ⇒ **{s}**")
    return dict(text=f"Berechne $f(-x)$ für $f(x) = {ptex([(a, n1), (b, n2)])}$. "
                     f"Gib die neuen Zahlen vor ${v1}$ und ${v2}$ an.",
                felder=[(f"Zahl vor x{hoch[n1]} =", F(a2)), (f"Zahl vor x{hoch[n2]} =", F(b2)), ("Symmetrie", s, SYM)],
                loesung=loes)


def s_graph():
    art, v = random.choice(SYM), random.choice([1, -1])
    if art == SYM[0]:
        g, hoch = FORMEN[random.choice([2, 4, 6])][0], random.choice([-1, 0, 1])
        fn = lambda x: v * g(x) + hoch
        grund = "Links und rechts der y-Achse sieht der Graph gespiegelt aus (zuklappen)."
    elif art == SYM[1]:
        g = FORMEN[random.choice([1, 3, 5])][0]
        fn = lambda x: v * g(x)
        grund = "Dreht man den Graphen um den Ursprung auf den Kopf, sieht er gleich aus."
    else:
        g, rechts, hoch = random.choice([(FORMEN[2][0], 2, 0), (FORMEN[2][0], -2, 0), (FORMEN[3][0], 0, 2), (FORMEN[3][0], 1, 1)])
        fn = lambda x: v * g(x - rechts) + hoch
        grund = "Er passt weder beim Zuklappen an der y-Achse noch beim Drehen um den Ursprung."

    def plot():
        fig, ax = koordinatensystem(xr=(-5, 5), yr=(-5, 5))
        kurve(ax, fn, color=LILA)
        return fig

    return dict(text="Welche Symmetrie hat der Graph? (zur y-Achse oder zum Ursprung)",
                felder=[("Symmetrie", art, SYM)], loesung=f"{grund}\n\n⇒ **{art}**", plot=plot)


def l_sym_potenz():
    a, n = _nz(-5, 5), random.randint(0, 7)
    if n == 0:
        tip = f"Die Zahl ohne x zählt als $x^0$: ${a} = {a}x^0$. **0 ist gerade.**"
    elif n == 1:
        tip = "Ein einzelnes x ist $x^1$. **1 ist ungerade.**"
    else:
        tip = f"Die Hochzahl ist {n}, also **{GERADE[n % 2]}**."
    s = symmetrie([n])
    return dict(text=f"Welche Symmetrie hat $f(x) = {ptex([(a, n)])}$?", felder=[("Symmetrie", s, SYM[:2])],
                loesung=f"{tip}\n\n⇒ **{s}**")


def l_sym_zwei():
    t = sorted(_sym_polynom(2), key=lambda cn: -cn[1])
    return dict(text=f"Schau nur auf die Hochzahlen: $f(x) = {ptex(t)}$",
                felder=[("Symmetrie", symmetrie(n for _, n in t), SYM)], loesung=_sym_loesung(t))


# ---------------------------------------------- Nullstellen & y-Achsenabschnitt
def n_y_achse():
    typ = random.choice(["normal", "faktoren", "klammer"])
    if typ == "normal":
        a, b, c = _nz(-4, 4), _nz(-9, 9), random.randint(-9, 9)
        f, rechnung = quad_tex(a, b, c), f"{a} \\cdot 0^2 {plus(b)} \\cdot 0 {plus(c)}"
    elif typ == "faktoren":
        a, (x1, x2) = random.choice([1, -1, 2, -2, 3]), _zwei(-5, 5)
        c = a * x1 * x2
        f = fact_tex(a, x1, x2)
        rechnung = f"{a} \\cdot {kl(-x1)} \\cdot {kl(-x2)}"
    else:
        d, e = _nz(-5, 5), _nz(-9, 9)
        c = d * d + e
        f, rechnung = spf_tex(1, d, e), f"{kl(-d)}^2 {plus(e)}"
    return dict(text=f"Wo schneidet $f(x) = {f}$ die y-Achse? Gib den y-Wert an.", felder=[("y =", F(c))],
                loesung=f"$x = 0$ einsetzen: $f(0) = {rechnung} = {c}$\n\n⇒ Schnittpunkt $(0|{c})$")


def n_nullprodukt():
    if random.random() < 0.5:
        k, x2 = _nz(-5, 5), _nz(-7, 7)
        gl, x1 = f"{ftex(k) if abs(k) != 1 else '-' if k < 0 else ''}x{lin_factor(x2)}", 0
        schritt = f"$x = 0$ oder ${lin_factor(x2)[1:-1]} = 0$"
    else:
        k, (x1, x2) = random.randint(2, 4), _zwei()
        if x1 == 0 or x2 == 0:
            x1, x2 = -3, 4
        innen = ptex([(k, 1), (-k * x1, 0)])
        gl = f"({innen}){lin_factor(x2)}"
        schritt = f"${innen} = 0$ oder ${lin_factor(x2)[1:-1]} = 0$"
    return dict(text=f"Löse mit dem Satz vom Nullprodukt: ${gl} = 0$", felder=_xx(x1, x2), tausch=([0], [1]),
                loesung=f"Ein Produkt ist 0, wenn **ein Faktor 0** ist:\n\n{schritt}\n\n⇒ $x = {x1}$ oder $x = {x2}$")


def _nullstellen_aufgabe(a, b, c, text, hinweis=" (Nur eine Nullstelle? Dann beide Felder gleich.)"):
    x, weg = loese(a, b, c)
    return dict(text=text + hinweis, felder=_xx(*x), tausch=([0], [1]),
                loesung=weg + (f"**Nullstellen:** $x_1 = {ftex(x[0])}$ und $x_2 = {ftex(x[1])}$" if x[0] != x[1]
                               else f"**Nur eine (doppelte) Nullstelle:** $x = {ftex(x[0])}$"))


def n_ausklammern():
    a, x2 = random.choice([1, -1, 2, 3, 4, -2]), _nz(-8, 8)
    return _nullstellen_aufgabe(a, -a * x2, 0, f"Berechne die Nullstellen von $f(x) = {quad_tex(a, -a * x2, 0)}$.", "")


def n_umformen():
    if random.random() < 0.6:
        a, w = random.choice([1, 2, 3, -1, -2, 4]), random.randint(1, 8)
        return _nullstellen_aufgabe(a, 0, -a * w * w, f"Löse durch Umformen: ${quad_tex(a, 0, -a * w * w)} = 0$", "")
    d, w = _nz(-5, 5), random.randint(1, 6)
    lo, hi = d - w, d + w
    loes = (f"Umformen: ${lin_factor(d)}^2 = {w * w}$\n\nWurzel ziehen (±!): ${lin_factor(d)[1:-1]} = {w}$ oder "
            f"${lin_factor(d)[1:-1]} = -{w}$\n\n⇒ $x = {hi}$ oder $x = {lo}$")
    return dict(text=f"Löse durch Umformen: ${spf_tex(1, d, -w * w)} = 0$", felder=_xx(lo, hi), tausch=([0], [1]), loesung=loes)


def n_pq():
    a = random.choice([F(1), F(1), F(-1), F(2), F(3), F(-2), F(1, 2)])
    x1, x2 = random.choice([k for k in range(-6, 7) if k]), random.choice([k for k in range(-6, 7) if k])
    if x1 == -x2:
        x2 = x1
    if a == F(1, 2) and ((x1 + x2) % 2 or (x1 * x2) % 2):
        a = F(2)
    b, c = -a * (x1 + x2), a * x1 * x2
    return _nullstellen_aufgabe(a, b, c, f"Berechne die Nullstellen von $f(x) = {quad_tex(a, b, c)}$.")


def _d_und_p():
    """Zufälliges x² + px + q mit geradem p; D < 0, = 0 und > 0 gleich häufig"""
    h = _nz(-5, 5)
    d = random.choice([random.randint(-8, -1), 0, random.randint(1, 16)])
    return 2 * h, h * h - d, d


def _fall(d):
    return 0 if d > 0 else 1 if d == 0 else 2


def n_anzahl():
    p, q, d = _d_und_p()
    fall = ANZAHL[_fall(d)]
    loes = (f"$D = \\left(\\frac{{p}}{{2}}\\right)^2 - q = {p * p // 4} - {kl(q)} = {d}$\n\n"
            f"$D {'>' if d > 0 else '=' if d == 0 else '<'} 0$ ⇒ **{fall}**")
    return dict(text=f"Wie viele Nullstellen hat $f(x) = {quad_tex(1, p, q)}$? Berechne die Diskriminante D "
                     "(die Zahl unter der Wurzel in der pq-Formel).",
                felder=[("D =", F(d)), ("Anzahl", fall, ANZAHL)], loesung=loes)


def l_y_achse():
    b, c = _nz(-6, 6), _nz(-9, 9)
    return dict(text=f"Wo schneidet $f(x) = {quad_tex(1, b, c)}$ die **y-Achse**? Gib den y-Wert an.",
                felder=[("y =", F(c))],
                loesung=f"Auf der y-Achse ist $x = 0$. Übrig bleibt die Zahl ohne x:\n\n$f(0) = {c}$ ⇒ Punkt $(0|{c})$")


def l_klammern():
    x1, x2 = _zwei()
    if 0 in (x1, x2):
        x1, x2 = 2, -5
    return dict(text=f"Lies die Lösungen ab: ${lin_factor(x1)}{lin_factor(x2)} = 0$", felder=_xx(x1, x2), tausch=([0], [1]),
                loesung=(f"Ein Produkt ist 0, wenn **ein Faktor 0** ist:\n\n"
                         f"${lin_factor(x1)[1:-1]} = 0 \\Rightarrow x = {x1}$ und ${lin_factor(x2)[1:-1]} = 0 \\Rightarrow x = {x2}$\n\n"
                         "Merke: In der Klammer **Vorzeichen umdrehen**."))


def l_x_quadrat():
    w = random.randint(1, 10)
    return dict(text=f"Löse $x^2 = {w * w}$. (Es gibt zwei Lösungen!)", felder=_xx(-w, w), tausch=([0], [1]),
                loesung=(f"Welche Zahl mal sich selbst ergibt {w * w}?\n\n${w} \\cdot {w} = {w * w}$ und auch "
                         f"$(-{w}) \\cdot (-{w}) = {w * w}$\n\n⇒ $x = {w}$ und $x = -{w}$"))


def l_ausklammern():
    x2 = _nz(-9, 9)
    return dict(text=f"Löse ${quad_tex(1, -x2, 0)} = 0$. Tipp: Klammere x aus.", felder=_xx(0, x2), tausch=([0], [1]),
                loesung=(f"In jedem Teil steckt ein x. Zieh es nach vorne:\n\n$x \\cdot {lin_factor(x2)} = 0$\n\n"
                         f"Der erste Faktor ist 0 ⇒ $x = 0$. Die Klammer ist 0 ⇒ $x = {x2}$"))


def l_pq():
    h, w = _nz(-4, 4), random.randint(1, 4)
    if h * h == w * w:
        w += 1
    p, q = -2 * h, h * h - w * w
    weg = loese(1, p, q)[1]
    return dict(text=f"Löse ${quad_tex(1, p, q)} = 0$ mit der pq-Formel. Schreibe zuerst p und q auf.",
                felder=[("p =", F(p)), ("q =", F(q))] + _xx(h - w, h + w), tausch=([2], [3]),
                loesung=weg + f"⇒ $x = {h - w}$ oder $x = {h + w}$")


# ---------------------------------------------- Linearfaktordarstellung
def f_zerlegen():
    a = random.choice([1, 1, -1, 2, 3, -2])
    x1, x2 = random.randint(-6, 6), random.randint(-6, 6)
    if x1 == x2 == 0:
        x2 = 4
    b, c = -a * (x1 + x2), a * x1 * x2
    x, weg = loese(a, b, c)
    return dict(text=f"Zerlege $f(x) = {quad_tex(a, b, c)}$ in Linearfaktoren: $f(x) = a(x - x_1)(x - x_2)$. "
                     "(Doppelte Nullstelle: beide Felder gleich)",
                felder=[("a =", F(a))] + _xx(*x), tausch=([1], [2]),
                loesung=(f"**a** ist die Zahl vor $x^2$: $a = {a}$\n\n" + weg +
                         f"Einsetzen (Vorzeichen drehen, a davor): $f(x) = {fact_tex(a, *x)}$"))


def f_ausmultiplizieren():
    a, (x1, x2) = random.choice([1, -1, 2, -2, 3]), _zwei(-5, 5)
    s, pr = -(x1 + x2), x1 * x2
    loes = f"Klammern ausmultiplizieren: ${fact_tex(1, x1, x2)} = {quad_tex(1, s, pr)}$\n\n"
    if a != 1:
        loes += f"Alles mal {kl(a)}: ${quad_tex(a, a * s, a * pr)}$\n\n"
    return dict(text=f"Bringe $f(x) = {fact_tex(a, x1, x2)}$ in die Form $ax^2 + bx + c$. Gib b und c an.",
                felder=[("b =", F(a * s)), ("c =", F(a * pr))], loesung=loes + f"⇒ $b = {a * s}$, $c = {a * pr}$")


def f_graph():
    a = random.choice([1, -1])
    x1 = random.randint(-5, 2)
    x2 = x1 + random.randint(1, 4)

    def plot():
        fig, ax = koordinatensystem()
        kurve(ax, lambda x: a * (x - x1) * (x - x2), color=ROT)
        return fig

    return dict(text="Lies die Nullstellen ab und bestimme a. (a ist hier 1 oder −1)",
                felder=[("a =", F(a))] + _xx(x1, x2), tausch=([1], [2]), plot=plot,
                loesung=(f"Schnittpunkte mit der x-Achse: $x_1 = {x1}$ und $x_2 = {x2}$\n\n"
                         f"Nach {'oben' if a > 0 else 'unten'} geöffnet ⇒ $a = {a}$\n\n"
                         f"**Ergebnis:** $f(x) = {fact_tex(a, x1, x2)}$"))


def l_klammern_bauen():
    x1, x2 = _zwei()
    if 0 in (x1, x2):
        x1, x2 = -3, 2
    return dict(text=f"Die Nullstellen sind **{x1}** und **{x2}**. Welche Zahlen (mit Vorzeichen) gehören in die Klammern? "
                     "$f(x) = (x \\;\\square)(x \\;\\square)$",
                felder=[("1. Klammer: x und dann", F(-x1)), ("2. Klammer: x und dann", F(-x2))], tausch=([0], [1]),
                loesung=(f"**Vorzeichen umdrehen:** aus {x1} wird {plus(-x1)}, aus {x2} wird {plus(-x2)}\n\n"
                         f"$f(x) = {lin_factor(x1)}{lin_factor(x2)}$"))


def l_a_und_nullstellen():
    a, (x1, x2) = random.choice([2, 3, 4, 5, -2, -3, -4]), _zwei()
    if 0 in (x1, x2):
        x1, x2 = -1, 3
    return dict(text=f"Lies ab: $f(x) = {fact_tex(a, x1, x2)}$", felder=[("a =", F(a))] + _xx(x1, x2), tausch=([1], [2]),
                loesung=(f"Die Zahl ganz vorne ist $a = {a}$.\n\nIn den Klammern Vorzeichen umdrehen: "
                         f"$x_1 = {x1}$, $x_2 = {x2}$\n\n**a ist keine Nullstelle!**"))


# ---------------------------------------------- Gegenseitige Lage
def _pp(p1, p2):
    return [("S₁: x =", F(p1[0])), ("S₁: y =", F(p1[1])), ("S₂: x =", F(p2[0])), ("S₂: y =", F(p2[1]))]


def _schnitt(f, g, text):
    """f, g: (a, b, c) – zwei Schnittpunkte mit ganzzahligem x"""
    diff = [u - v for u, v in zip(f, g)]
    x, weg = loese(*diff)
    wert = lambda t: g[0] * t * t + g[1] * t + g[2]
    p = [(t, wert(t)) for t in x]
    loes = (f"**Gleichsetzen:** ${quad_tex(*f)} = {quad_tex(*g)}$\n\n**Alles auf eine Seite:** ${quad_tex(*diff)} = 0$\n\n"
            + weg + f"**y ausrechnen** (in g einsetzen): $g({ftex(p[0][0])}) = {ftex(p[0][1])}$, "
            f"$g({ftex(p[1][0])}) = {ftex(p[1][1])}$\n\n"
            f"**Ergebnis:** $S_1({ftex(p[0][0])}|{ftex(p[0][1])})$ und $S_2({ftex(p[1][0])}|{ftex(p[1][1])})$")
    return dict(text=text, felder=_pp(*p), tausch=([0, 1], [2, 3]), loesung=loes)


def g_gerade():
    (x1, x2), a = _zwei(-4, 5), random.choice([1, 1, 1, -1, 2])
    m, n = _nz(-3, 3), random.randint(-5, 5)
    f, g = (a, m - a * (x1 + x2), n + a * x1 * x2), (0, m, n)
    return _schnitt(f, g, f"Berechne die Schnittpunkte von $f(x) = {quad_tex(*f)}$ und $g(x) = {quad_tex(*g)}$.")


def g_parabeln():
    (x1, x2), a = _zwei(-3, 4), random.choice([1, 1, 2])
    a2 = random.choice([k for k in (-1, 1, 2) if k + a != 0])
    b, c = random.randint(-3, 3), random.randint(-4, 4)
    f, g = (a2 + a, b - a * (x1 + x2), c + a * x1 * x2), (a2, b, c)
    return _schnitt(f, g, f"Berechne die Schnittpunkte der Parabeln $f(x) = {quad_tex(*f)}$ und $g(x) = {quad_tex(*g)}$.")


def g_anzahl():
    p, q, d = _d_und_p()
    m, n = _nz(-3, 3), random.randint(-4, 4)
    fall = PUNKTE[_fall(d)]
    loes = (f"**Gleichsetzen und alles auf eine Seite:** ${quad_tex(1, p, q)} = 0$\n\n"
            f"$D = {p * p // 4} - {kl(q)} = {d}$\n\n$D {'>' if d > 0 else '=' if d == 0 else '<'} 0$ ⇒ **{fall}**")
    return dict(text=f"Wie liegen $f(x) = {quad_tex(1, p + m, q + n)}$ und $g(x) = {quad_tex(0, m, n)}$ zueinander? "
                     "Berechne die Diskriminante D.",
                felder=[("D =", F(d)), ("Lage", fall, PUNKTE)], loesung=loes)


def g_graph():
    while True:
        (x1, x2), m, n = _zwei(-4, 4), random.choice([-2, -1, 0, 1, 2]), random.randint(-3, 3)
        if x2 - x1 <= 4 and all(abs(m * x + n) <= 5 for x in (x1, x2)):
            break

    def plot():
        fig, ax = koordinatensystem()
        kurve(ax, lambda x: (x - x1) * (x - x2) + m * x + n, color=ROT)
        kurve(ax, lambda x: m * x + n, color=BLAU)
        return fig

    p1, p2 = (x1, m * x1 + n), (x2, m * x2 + n)
    return dict(text="Lies die beiden Schnittpunkte ab.", felder=_pp(p1, p2), tausch=([0, 1], [2, 3]), plot=plot,
                loesung=(f"Dort, wo sich die Graphen treffen: erst **x** (rechts/links), dann **y** (hoch/runter).\n\n"
                         f"$S_1({p1[0]}|{p1[1]})$ und $S_2({p2[0]}|{p2[1]})$"))


def l_eine_seite():
    b, c, m, n = _nz(-5, 5), random.randint(-6, 6), _nz(-4, 4), _nz(-6, 6)
    p, q = b - m, c - n
    loes = (f"${quad_tex(1, b, c)} = {quad_tex(0, m, n)}$\n\nAlles von rechts nach links holen, dabei das **Vorzeichen drehen**:\n\n"
            f"- Zahl vor x: ${b} {plus(-m)} = {p}$\n- Zahl ohne x: ${c} {plus(-n)} = {q}$\n\n⇒ ${quad_tex(1, p, q)} = 0$")
    return dict(text=f"Setze $f(x) = {quad_tex(1, b, c)}$ und $g(x) = {quad_tex(0, m, n)}$ gleich. Bring alles auf eine Seite: "
                     "$x^2 + px + q = 0$. Wie groß sind p und q?",
                felder=[("p =", F(p)), ("q =", F(q))], loesung=loes)


def l_y_wert():
    x, m, n = _nz(-5, 5), _nz(-4, 4), random.randint(-6, 6)
    y = m * x + n
    return dict(text=f"Zwei Graphen schneiden sich bei $x = {x}$. Einer davon ist $g(x) = {quad_tex(0, m, n)}$. "
                     "Wie groß ist der y-Wert des Schnittpunkts?",
                felder=[("y =", F(y))],
                loesung=f"x in g einsetzen: $g({x}) = {m} \\cdot {kl(x)} {plus(n)} = {y}$\n\n⇒ $S({x}|{y})$")


def l_d_deuten():
    d = random.choice([random.randint(-9, -1), 0, random.randint(1, 20)])
    fall = PUNKTE[_fall(d)]
    return dict(text=f"Beim Gleichsetzen steht unter der Wurzel die Zahl **{d}**. Wie viele gemeinsame Punkte gibt es?",
                felder=[("Anzahl", fall, PUNKTE)],
                loesung=("- größer als 0 ⇒ 2 Schnittpunkte\n- genau 0 ⇒ 1 Berührpunkt\n- kleiner als 0 ⇒ kein gemeinsamer Punkt\n\n"
                         f"Hier: {d} ⇒ **{fall}**"))


AUFGABEN = {
    VERLAUF: {"Verlauf bestimmen": v_verlauf, "Grad, Leitkoeffizient, y-Achsenabschnitt": v_kennzahlen,
              "Graph deuten": v_graph},
    SYMMETRIE: {"Exponenten anschauen": s_exponenten, "Erst ausmultiplizieren": s_klammer,
                "Mit f(−x) nachweisen": s_minus_x, "Am Graphen erkennen": s_graph},
    NULLSTELLEN: {"pq-Formel": n_pq, "Satz vom Nullprodukt": n_nullprodukt, "Ausklammern": n_ausklammern,
                  "Umformen und Wurzel ziehen": n_umformen, "Anzahl mit Diskriminante": n_anzahl,
                  "y-Achsenabschnitt": n_y_achse},
    LINEARFAKTOR: {"In Linearfaktoren zerlegen": f_zerlegen, "Ausmultiplizieren": f_ausmultiplizieren,
                   "Aus dem Graphen": f_graph},
    LAGE: {"Parabel und Gerade": g_gerade, "Zwei Parabeln": g_parabeln, "Lage mit Diskriminante": g_anzahl,
           "Schnittpunkte ablesen": g_graph},
}

AUFGABEN_LEICHT = {
    VERLAUF: {"Höchste Hochzahl finden": l_grad, "Verlauf bestimmen": l_verlauf},
    SYMMETRIE: {"Eine Potenz": l_sym_potenz, "Zwei Potenzen": l_sym_zwei, "Am Graphen erkennen": s_graph},
    NULLSTELLEN: {"y-Achsenabschnitt": l_y_achse, "Nullstellen aus Klammern": l_klammern, "x ausklammern": l_ausklammern,
                  "x² = Zahl lösen": l_x_quadrat, "pq-Formel": l_pq},
    LINEARFAKTOR: {"Klammern bauen": l_klammern_bauen, "Ablesen": l_a_und_nullstellen},
    LAGE: {"Schnittpunkte ablesen": g_graph, "Alles auf eine Seite": l_eine_seite, "y-Wert ausrechnen": l_y_wert,
           "Wie viele Punkte?": l_d_deuten},
}
