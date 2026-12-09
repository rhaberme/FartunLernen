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


# ------------------------------------------------------------------ Aufgaben
# Jede Aufgabe: dict(text, felder=[(label, wert)], loesung=markdown, plot=fn|None, ungeordnet=bool)

STEIGUNGEN = [F(k) for k in (-3, -2, -1, 1, 2, 3)] + [F(1, 2), F(-1, 2), F(2, 3), F(-2, 3), F(3, 2), F(-1, 3), F(1, 3)]


def lin_zwei_punkte():
    m = random.choice(STEIGUNGEN)
    b = random.randint(-5, 5)
    q = m.denominator
    x1 = q * random.randint(-3, 1)
    x2 = x1 + q * random.randint(1, 3)
    y1, y2 = m * x1 + b, m * x2 + b
    text = f"Bestimme die Gleichung der Geraden durch $A({x1}|{ftxt(y1)})$ und $B({x2}|{ftxt(y2)})$."
    loes = (
        f"**① Steigung:** $m = \\dfrac{{y_2-y_1}}{{x_2-x_1}} = \\dfrac{{{ftex(y2)} - ({ftex(y1)})}}{{{x2} - ({x1})}}"
        f" = \\dfrac{{{ftex(y2 - y1)}}}{{{x2 - x1}}} = {ftex(m)}$\n\n"
        f"**② A einsetzen:** ${ftex(y1)} = {ftex(m)} \\cdot ({x1}) + b \\Rightarrow {ftex(y1)} = {ftex(m * x1)} + b \\Rightarrow b = {ftex(b)}$\n\n"
        f"**Ergebnis:** $f(x) = {lin_tex(m, b)}$"
    )
    return dict(text=text, felder=[("m =", m), ("b =", b)], loesung=loes)


def lin_punkt_steigung():
    m = random.choice(STEIGUNGEN)
    b = random.randint(-6, 6)
    x = m.denominator * random.randint(-2, 2) or m.denominator
    y = m * x + b
    if random.random() < 0.4:
        b2 = random.choice([k for k in range(-5, 6) if k != b])
        text = (f"Eine Gerade ist **parallel** zu $y = {lin_tex(m, b2)}$ und geht durch $P({x}|{ftxt(y)})$. "
                "Bestimme ihre Gleichung.")
        start = f"Parallel ⇒ gleiche Steigung: $m = {ftex(m)}$\n\n"
    else:
        text = f"Eine Gerade hat die Steigung $m = {ftex(m)}$ und geht durch $P({x}|{ftxt(y)})$. Bestimme b."
        start = ""
    loes = (start + f"P einsetzen: ${ftex(y)} = {ftex(m)} \\cdot ({x}) + b \\Rightarrow {ftex(y)} = {ftex(m * x)} + b"
            f" \\Rightarrow b = {ftex(b)}$\n\n**Ergebnis:** $f(x) = {lin_tex(m, b)}$")
    return dict(text=text, felder=[("m =", m), ("b =", b)], loesung=loes)


def lin_ablesen():
    m = random.choice([s for s in STEIGUNGEN if s.denominator <= 2 or abs(s) < 1])
    b = random.randint(-4, 4)

    def plot():
        fig, ax = koordinatensystem()
        kurve(ax, lambda x: m * x + b)
        return fig

    loes = (f"**b** ablesen: Die Gerade schneidet die y-Achse bei $(0|{b})$ ⇒ $b = {b}$\n\n"
            f"**m** mit Steigungsdreieck: {m.denominator} nach rechts, {abs(m.numerator)} nach "
            f"{'oben' if m > 0 else 'unten'} ⇒ $m = {ftex(m)}$\n\n**Ergebnis:** $f(x) = {lin_tex(m, b)}$")
    return dict(text="Lies die Funktionsgleichung der Geraden ab.", felder=[("m =", m), ("b =", b)],
                loesung=loes, plot=plot)


def lin_nullstelle():
    m = random.choice(STEIGUNGEN)
    b = random.choice([k for k in range(-8, 9) if k != 0])
    x0 = -F(b) / m
    text = f"Berechne die Nullstelle von $f(x) = {lin_tex(m, b)}$. (Brüche als z. B. `3/2` eingeben)"
    loes = (f"$f(x) = 0$ setzen: ${lin_tex(m, b)} = 0 \\Rightarrow {ftex(m)}x = {ftex(-b)} "
            f"\\Rightarrow x = {ftex(x0)}$\n\nNullstelle: $N({ftex(x0)}|0)$")
    return dict(text=text, felder=[("x =", x0)], loesung=loes)


def quad_scheitel():
    a = random.choice([F(1), F(1), F(-1), F(2), F(-2), F(3)])
    d, e = random.choice([-4, -3, -2, -1, 1, 2, 3, 4]), random.randint(-6, 6)
    b, c = -2 * a * d, a * d * d + e
    text = (f"Bringe $f(x) = {poly_tex((a, 'x^2'), (b, 'x'), (c, ''))}$ mit quadratischer Ergänzung in die "
            "Scheitelpunktform $a(x-d)^2+e$. Gib den Scheitelpunkt $S(d|e)$ an.")
    h = b / a / 2  # halber Koeffizient
    if a == 1:
        loes = (f"$f(x) = {poly_tex((1, 'x^2'), (b, 'x'), (c, ''))}$\n\n"
                f"Hälfte von {ftex(abs(b))} ist {ftex(abs(h))}, quadriert {ftex(h * h)}:\n\n"
                f"$= {poly_tex((1, 'x^2'), (b, 'x'))} + {ftex(h * h)} - {ftex(h * h)} {'+' if c >= 0 else '-'} {ftex(abs(c))}$\n\n"
                f"$= {lin_factor(-h)}^2 {'+' if e >= 0 else '-'} {ftex(abs(e))}$\n\n")
    else:
        loes = (f"**a = {ftex(a)} ausklammern** (nur aus den x-Termen):\n\n"
                f"$f(x) = {ftex(a)}\\left({poly_tex((1, 'x^2'), (b / a, 'x'))}\\right) {'+' if c >= 0 else '-'} {ftex(abs(c))}$\n\n"
                f"Quadratische Ergänzung in der Klammer (± {ftex(h * h)}):\n\n"
                f"$= {ftex(a)}\\left[{lin_factor(-h)}^2 - {ftex(h * h)}\\right] {'+' if c >= 0 else '-'} {ftex(abs(c))}$\n\n"
                f"Klammer auflösen: $= {ftex(a)}{lin_factor(-h)}^2 {'+' if -a * h * h >= 0 else '-'} {ftex(abs(a * h * h))} "
                f"{'+' if c >= 0 else '-'} {ftex(abs(c))}$\n\n")
    loes += (f"**Ergebnis:** $f(x) = {spf_tex(a, d, e)}$  ⇒  $S({d}|{e})$\n\n"
             f"*Schnellweg zur Kontrolle:* $x_S = -\\frac{{b}}{{2a}} = {ftex(d)}$, $y_S = f({d}) = {e}$")
    return dict(text=text, felder=[("d =", F(d)), ("e =", F(e))], loesung=loes)


def quad_nullstellen():
    a = random.choice([F(1), F(1), F(1), F(-1), F(2), F(3)])
    x1, x2 = random.randint(-6, 6), random.randint(-6, 6)
    b, c = -a * (x1 + x2), a * x1 * x2
    text = (f"Berechne die Nullstellen von $f(x) = {poly_tex((a, 'x^2'), (b, 'x'), (c, ''))}$ "
            "und gib die faktorisierte Form an. (Doppelte Nullstelle: beide Felder gleich)")
    loes = ""
    if c == 0:
        loes += (f"**Kein c ⇒ x ausklammern:** $x\\left({poly_tex((a, 'x'), (b, ''))}\\right) = 0$ "
                 f"⇒ $x = 0$ oder ${poly_tex((a, 'x'), (b, ''))} = 0 \\Rightarrow x = {ftex(-b / a)}$\n\n")
    elif b == 0:
        loes += (f"**Kein b ⇒ nach x² auflösen:** $x^2 = {ftex(-c / a)}$ ⇒ $x = \\pm{ftex(abs(x1))}$\n\n")
    else:
        p, q = b / a, c / a
        if a != 1:
            loes += f"**Durch {ftex(a)} teilen:** ${poly_tex((1, 'x^2'), (p, 'x'), (q, ''))} = 0$\n\n"
        rad = (p / 2) ** 2 - q
        w = F(abs(x1 - x2), 2)
        loes += (f"**pq-Formel** mit $p = {ftex(p)}$, $q = {ftex(q)}$:\n\n"
                 f"$x = -\\frac{{p}}{{2}} \\pm \\sqrt{{\\left(\\frac{{p}}{{2}}\\right)^2 - q}}"
                 f" = {ftex(-p / 2)} \\pm \\sqrt{{{ftex((p / 2) ** 2)} - ({ftex(q)})}}"
                 f" = {ftex(-p / 2)} \\pm \\sqrt{{{ftex(rad)}}} = {ftex(-p / 2)} \\pm {ftex(w)}$\n\n")
    lo, hi = sorted((x1, x2))
    loes += (f"**Nullstellen:** $x_1 = {lo}$, $x_2 = {hi}$\n\n"
             f"**Faktorisierte Form:** $f(x) = {fact_tex(a, lo, hi)}$")
    return dict(text=text, felder=[("x₁ =", F(lo)), ("x₂ =", F(hi))], loesung=loes, ungeordnet=True)


def quad_ausmultiplizieren():
    a = random.choice([F(1), F(-1), F(2), F(-2), F(3), F(1, 2)])
    d, e = random.randint(-4, 4), random.randint(-5, 5)
    if d == 0:
        d = random.choice([-2, 3])
    b, c = -2 * a * d, a * d * d + e
    text = (f"Bringe $f(x) = {spf_tex(a, d, e)}$ in die allgemeine Form $ax^2 + bx + c$. "
            "Gib b und c an.")
    loes = (f"**Binomische Formel:** ${lin_factor(d)}^2 = {poly_tex((1, 'x^2'), (-2 * d, 'x'), (d * d, ''))}$\n\n"
            f"$f(x) = {a_prefix(a) if a not in (1, -1) else ('-' if a == -1 else '')}"
            f"\\left({poly_tex((1, 'x^2'), (-2 * d, 'x'), (d * d, ''))}\\right) {'+' if e >= 0 else '-'} {abs(e)}$\n\n"
            f"$= {poly_tex((a, 'x^2'), (b, 'x'), (a * d * d, ''))} {'+' if e >= 0 else '-'} {abs(e)}$\n\n"
            f"**Ergebnis:** $f(x) = {poly_tex((a, 'x^2'), (b, 'x'), (c, ''))}$")
    return dict(text=text, felder=[("b =", b), ("c =", c)], loesung=loes)


def quad_ablesen():
    a = random.choice([F(1), F(-1), F(1, 2), F(-1, 2), F(2), F(-2)])
    d, e = random.randint(-3, 3), random.randint(-4, 4)

    def plot():
        fig, ax = koordinatensystem()
        kurve(ax, lambda x: a * (x - d) ** 2 + e, color=ROT)
        return fig

    loes = (f"**Scheitelpunkt** ablesen: $S({d}|{e})$\n\n"
            f"**a** bestimmen: Vom Scheitel 1 nach rechts geht es {abs(a)} nach "
            f"{'oben' if a > 0 else 'unten'} ⇒ $a = {ftex(a)}$ "
            f"(bei Normalparabel wäre es genau 1)\n\n"
            f"**Ergebnis:** $f(x) = {spf_tex(a, d, e)}$")
    return dict(text="Lies die Funktionsgleichung in **Scheitelpunktform** $f(x) = a(x-d)^2+e$ ab.",
                felder=[("a =", a), ("d =", F(d)), ("e =", F(e))], loesung=loes, plot=plot)


def potenz_exponent():
    v = random.choice("xyab")
    typ = random.choice(["mal", "durch", "hoch", "mix", "neg", "bruch"])
    p, q, r = random.randint(2, 9), random.randint(2, 7), random.randint(1, 5)
    if typ == "mal":
        expr, n, regel = f"{v}^{{{p}}} \\cdot {v}^{{{q}}}", F(p + q), f"Exponenten addieren: ${p} + {q} = {p + q}$"
    elif typ == "durch":
        expr, n, regel = f"\\dfrac{{{v}^{{{p}}}}}{{{v}^{{{q}}}}}", F(p - q), f"Exponenten subtrahieren: ${p} - {q} = {p - q}$"
    elif typ == "hoch":
        q = random.randint(2, 4)
        expr, n, regel = f"\\left({v}^{{{p}}}\\right)^{{{q}}}", F(p * q), f"Exponenten multiplizieren: ${p} \\cdot {q} = {p * q}$"
    elif typ == "mix":
        q = random.randint(2, 3)
        expr = f"\\dfrac{{\\left({v}^{{{p}}}\\right)^{{{q}}} \\cdot {v}^{{-{r}}}}}{{{v}^{{{p}}}}}"
        n = F(p * q - r - p)
        regel = f"Erst Klammer: ${p}\\cdot{q} = {p * q}$, dann ${p * q} + (-{r}) - {p} = {n}$"
    elif typ == "neg":
        expr = f"\\dfrac{{1}}{{{v}^{{{p}}}}} \\cdot {v}^{{{q}}}"
        n = F(q - p)
        regel = f"$\\frac{{1}}{{{v}^{{{p}}}}} = {v}^{{-{p}}}$, dann addieren: $-{p} + {q} = {q - p}$"
    else:
        k1, k2 = random.choice([(1, 3), (1, 1), (3, 5), (1, 5)])
        expr = f"{v}^{{\\frac{{{k1}}}{{2}}}} \\cdot {v}^{{\\frac{{{k2}}}{{2}}}}"
        n = F(k1 + k2, 2)
        regel = f"Addieren: $\\frac{{{k1}}}{{2}} + \\frac{{{k2}}}{{2}} = {ftex(n)}$"
    text = f"Schreibe als **eine** Potenz ${v}^n$ und gib n an:  $\\quad {expr}$"
    loes = f"{regel}\n\n**Ergebnis:** ${expr} = {v}^{{{ftex(n)}}}$"
    return dict(text=text, felder=[("n =", n)], loesung=loes)


def potenz_wert():
    typ = random.choice(["neg", "wurzel", "bruchexp", "gleicherexp", "null"])
    if typ == "neg":
        b, n = random.choice([(2, 3), (2, 2), (3, 2), (10, 2), (5, 2), (2, 4), (10, 3)])
        expr, val = f"{b}^{{-{n}}}", F(1, b ** n)
        loes = f"$a^{{-n}} = \\frac{{1}}{{a^n}}$: ${expr} = \\frac{{1}}{{{b}^{n}}} = {ftex(val)}$"
    elif typ == "wurzel":
        b, n = random.choice([(16, 2), (9, 2), (27, 3), (8, 3), (81, 4), (64, 3), (25, 2), (100, 2)])
        expr, val = f"{b}^{{\\frac{{1}}{{{n}}}}}", F(round(b ** (1 / n)))
        loes = f"$a^{{\\frac{{1}}{{n}}}} = \\sqrt[n]{{a}}$: ${expr} = \\sqrt[{n}]{{{b}}} = {val}$"
    elif typ == "bruchexp":
        b, n, m = random.choice([(8, 3, 2), (27, 3, 2), (16, 2, 3), (4, 2, 3), (16, 4, 3), (9, 2, 3)])
        w = round(b ** (1 / n))
        neg = random.random() < 0.35
        val = F(w ** m) if not neg else F(1, w ** m)
        expr = f"{b}^{{{'-' if neg else ''}\\frac{{{m}}}{{{n}}}}}"
        loes = (f"Erst Wurzel, dann hoch: $\\sqrt[{n}]{{{b}}} = {w}$, $\\;{w}^{m} = {w ** m}$"
                + (f", negativer Exponent ⇒ Kehrwert: ${ftex(val)}$" if neg else f" ⇒ ${val}$"))
    elif typ == "gleicherexp":
        a, b, n = random.choice([(2, 5, 3), (4, 25, 2), (12, 4, 3), (20, 5, 2), (18, 6, 3), (2, 50, 2)])
        mal = a * b in (10, 100) or a < b
        if mal:
            expr, val = f"{a}^{n} \\cdot {b}^{n}", F((a * b) ** n)
            loes = f"Gleicher Exponent: $({a}\\cdot{b})^{n} = {a * b}^{n} = {val}$"
        else:
            expr, val = f"{a}^{n} : {b}^{n}", F((a // b) ** n)
            loes = f"Gleicher Exponent: $({a}:{b})^{n} = {a // b}^{n} = {val}$"
    else:
        b = random.choice(["7", "123", "(-5)", "x"])
        expr, val = f"{b}^0 + 2^0", F(2)
        loes = f"Alles hoch 0 ist 1: $1 + 1 = 2$"
    text = f"Berechne (Brüche als z. B. `1/8`):  $\\quad {expr}$"
    return dict(text=text, felder=[("Ergebnis =", val)], loesung=loes)


AUFGABEN = {
    "Lineare Funktionen": {
        "Gerade durch 2 Punkte": lin_zwei_punkte,
        "Punkt + Steigung": lin_punkt_steigung,
        "Gerade ablesen": lin_ablesen,
        "Nullstelle": lin_nullstelle,
    },
    "Quadratische Funktionen": {
        "Nullstellen berechnen": quad_nullstellen,
        "Allg. Form → Scheitelpunktform": quad_scheitel,
        "Scheitelpunktform → allg. Form": quad_ausmultiplizieren,
        "Parabel ablesen": quad_ablesen,
    },
    "Potenzgesetze": {
        "Zu einer Potenz zusammenfassen": potenz_exponent,
        "Potenzen berechnen": potenz_wert,
    },
}


# ================================================================== LEICHT
def _nz(lo, hi):
    return random.choice([k for k in range(lo, hi + 1) if k != 0])


def l_m_b_ablesen():
    m, b = _nz(-5, 5), _nz(-9, 9)
    text = f"Gegeben ist $f(x) = {lin_tex(m, b)}$. Wie groß sind **m** (Steigung) und **b** (y-Achsenabschnitt)?"
    loes = (f"In $f(x) = m\\cdot x + b$ steht **m vor dem x** und **b allein**.\n\n"
            f"$f(x) = {lin_tex(m, b)}$  ⇒  $m = {m}$, $b = {b}$\n\n"
            f"Tipp: Das Vorzeichen gehört dazu! ${lin_tex(m, b)}$ hat $b = {b}$.")
    return dict(text=text, felder=[("m =", F(m)), ("b =", F(b))], loesung=loes)


def l_funktionswert():
    m, b, x = _nz(-4, 4), random.randint(-6, 6), random.randint(-3, 4)
    y = m * x + b
    text = f"Berechne $f({x})$ für $f(x) = {lin_tex(m, b)}$."
    loes = (f"Setze für **x** die Zahl **{x}** ein:\n\n"
            f"$f({x}) = {m} \\cdot ({x}) {'+' if b >= 0 else '-'} {abs(b)} = {m * x} {'+' if b >= 0 else '-'} {abs(b)} = {y}$")
    return dict(text=text, felder=[("f(x) =", F(y))], loesung=loes)


def l_gerade_ablesen():
    m, b = random.choice([1, 2, -1, -2, 3]), random.randint(-3, 3)

    def plot():
        fig, ax = koordinatensystem()
        kurve(ax, lambda x: m * x + b)
        ax.plot([0], [b], "o", color=ROT)
        return fig

    loes = (f"**b:** Der rote Punkt auf der y-Achse liegt bei **{b}** ⇒ $b = {b}$\n\n"
            f"**m:** Gehe vom roten Punkt **1 Kästchen nach rechts**. Dann musst du **{abs(m)} Kästchen "
            f"{'hoch' if m > 0 else 'runter'}** gehen, um wieder auf der Linie zu sein ⇒ $m = {m}$\n\n"
            f"**Ergebnis:** $f(x) = {lin_tex(m, b)}$")
    return dict(text="Lies **m** und **b** ab. (Der rote Punkt ist der y-Achsenabschnitt.)",
                felder=[("m =", F(m)), ("b =", F(b))], loesung=loes, plot=plot)


def l_nullstelle():
    m, x0 = random.choice([1, 2, 3, -1, -2]), random.randint(-4, 5)
    b = -m * x0
    if b == 0:
        x0, b = 2, -2 * m
    text = f"Wo ist die Nullstelle von $f(x) = {lin_tex(m, b)}$? (Setze $f(x) = 0$)"
    loes = (f"${lin_tex(m, b)} = 0$\n\n"
            f"| auf beiden Seiten ${'-' if b > 0 else '+'}\\,{abs(b)}$:  ${poly_tex((m, 'x'))} = {-b}$\n\n"
            + (f"| durch ${m}$ teilen:  $x = {x0}$" if m != 1 else f"$x = {x0}$"))
    return dict(text=text, felder=[("x =", F(x0))], loesung=loes)


def q_scheitel_ablesen():
    d, e = _nz(-5, 5), random.randint(-6, 6)
    text = f"Lies den Scheitelpunkt $S(\\,?\\,|\\,?\\,)$ von $f(x) = {spf_tex(1, d, e)}$ ab."
    loes = (f"Scheitelpunktform: $(x - d)^2 + e$ ⇒ $S(d|e)$\n\n"
            f"In der Klammer steht ${lin_factor(d)}$ ⇒ **Vorzeichen umdrehen** ⇒ $d = {d}$\n\n"
            f"Die Zahl hinten ist $e = {e}$ (Vorzeichen bleibt!)\n\n**Ergebnis:** $S({d}|{e})$")
    return dict(text=text, felder=[("x-Wert (d) =", F(d)), ("y-Wert (e) =", F(e))], loesung=loes)


def q_y_achse():
    b, c = random.randint(-6, 6), _nz(-9, 9)
    text = f"Wo schneidet $f(x) = {poly_tex((1, 'x^2'), (b, 'x'), (c, ''))}$ die **y-Achse**? Gib den y-Wert an."
    loes = (f"Auf der y-Achse ist $x = 0$. Alles mit x wird 0, übrig bleibt die Zahl ohne x:\n\n"
            f"$f(0) = 0 + 0 {'+' if c >= 0 else '-'} {abs(c)} = {c}$  ⇒  Schnittpunkt $(0|{c})$")
    return dict(text=text, felder=[("y =", F(c))], loesung=loes)


def q_ns_faktor():
    x1, x2 = _nz(-6, 6), _nz(-6, 6)
    while x2 == x1:
        x2 = _nz(-6, 6)
    text = f"Lies die Nullstellen von $f(x) = {lin_factor(x1)}{lin_factor(x2)}$ ab."
    loes = (f"Ein Produkt ist 0, wenn **ein Faktor 0** ist:\n\n"
            f"${lin_factor(x1)[1:-1]} = 0 \\Rightarrow x = {x1}$  und  ${lin_factor(x2)[1:-1]} = 0 \\Rightarrow x = {x2}$\n\n"
            f"Merke: In der Klammer **Vorzeichen umdrehen**.")
    lo, hi = sorted((x1, x2))
    return dict(text=text, felder=[("x₁ =", F(lo)), ("x₂ =", F(hi))], loesung=loes, ungeordnet=True)


def q_x_quadrat():
    w = random.randint(1, 10)
    text = f"Löse $x^2 = {w * w}$. (Es gibt zwei Lösungen!)"
    loes = (f"Welche Zahl mal sich selbst ergibt {w * w}?\n\n"
            f"${w} \\cdot {w} = {w * w}$ und auch $(-{w}) \\cdot (-{w}) = {w * w}$\n\n"
            f"⇒ $x = {w}$ und $x = -{w}$")
    return dict(text=text, felder=[("x₁ =", F(-w)), ("x₂ =", F(w))], loesung=loes, ungeordnet=True)


def p_regeln_leicht():
    v = random.choice("xab")
    typ = random.choice(["mal", "durch", "hoch"])
    p, q = random.randint(2, 5), random.randint(1, 4)
    if typ == "mal":
        expr, n = f"{v}^{p} \\cdot {v}^{q}", p + q
        loes = (f"**Mal ⇒ Hochzahlen plus:** ${p} + {q} = {n}$\n\n"
                f"Warum? ${v}^{p}$ sind {p} {v}'s, ${v}^{q}$ sind {q} {v}'s – zusammen {n} Stück.")
    elif typ == "durch":
        p = random.randint(4, 8)
        q = random.randint(1, p - 1)
        expr, n = f"{v}^{p} : {v}^{q}", p - q
        loes = f"**Geteilt ⇒ Hochzahlen minus:** ${p} - {q} = {n}$ (es kürzen sich {q} {v}'s weg)"
    else:
        q = random.randint(2, 3)
        expr, n = f"({v}^{p})^{q}", p * q
        loes = f"**Klammer hoch ⇒ Hochzahlen mal:** ${p} \\cdot {q} = {n}$"
    text = f"Schreibe als eine Potenz ${v}^n$:  $\\quad {expr}$  — wie groß ist n?"
    return dict(text=text, felder=[("n =", F(n))], loesung=loes + f"\n\n**Ergebnis:** ${expr} = {v}^{{{n}}}$")


def p_wert_leicht():
    b, n = random.choice([(2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (4, 2), (5, 2), (10, 2), (10, 3),
                          (5, 0), (7, 0), (1, 9), (10, 1)])
    text = f"Berechne:  $\\quad {b}^{n}$"
    if n == 0:
        loes = "**Alles hoch 0 ist 1.**"
    else:
        loes = f"${b}^{n}$ heißt: {n}-mal die {b} malnehmen: ${' \\cdot '.join([str(b)] * n)} = {b ** n}$"
    return dict(text=text, felder=[("Ergebnis =", F(b ** n))], loesung=loes)


AUFGABEN_LEICHT = {
    "Lineare Funktionen": {
        "m und b ablesen": l_m_b_ablesen,
        "Funktionswert berechnen": l_funktionswert,
        "Gerade ablesen": l_gerade_ablesen,
        "Nullstelle": l_nullstelle,
    },
    "Quadratische Funktionen": {
        "Scheitelpunkt ablesen": q_scheitel_ablesen,
        "y-Achsenabschnitt": q_y_achse,
        "Nullstellen aus Klammern": q_ns_faktor,
        "x² = Zahl lösen": q_x_quadrat,
    },
    "Potenzgesetze": {
        "Potenzregeln": p_regeln_leicht,
        "Potenzen ausrechnen": p_wert_leicht,
    },
}
