"""Lernseite in zwei Stufen: 'leicht' (kleine Schritte) und 'schwer' (Klassenarbeits-Niveau).
Die Bereiche zum Ausprobieren (probier_...) sind in beiden Stufen gleich."""
import math
from fractions import Fraction as F

import matplotlib.pyplot as plt
import streamlit as st

from mathe import (ANZAHL, BLAU, FORMEN, GERADE, LILA, PUNKTE, ROT, SYM, THEMEN, VORZEICHEN, fact_tex, ftex, kl,
                   koordinatensystem, kurve, ptex, quad_tex, symmetrie, wege)

PQ = r"x_{1,2} = -\frac{p}{2} \pm \sqrt{\left(\frac{p}{2}\right)^2 - q}"


def zeige(fig):
    st.pyplot(fig, width="content")
    plt.close(fig)


def seite_lernen(leicht):
    st.title("Lernen – leicht erklärt" if leicht else "Lernen")
    st.caption("Schritt für Schritt. Wenn das sitzt, stell links auf **Schwer**." if leicht else
               "Alles für die Klassenarbeit – mit Reglern zum Ausprobieren.")
    seiten = ([verlauf_leicht, symmetrie_leicht, nullstellen_leicht, linearfaktor_leicht, lage_leicht] if leicht else
              [verlauf_schwer, symmetrie_schwer, nullstellen_schwer, linearfaktor_schwer, lage_schwer])
    for tab, seite in zip(st.tabs(THEMEN), seiten):
        with tab:
            seite()


# =================================================================== AUSPROBIEREN
def probier_verlauf():
    st.subheader("Probier es aus")
    c1, c2 = st.columns(2)
    with c1:
        n = st.slider("Grad (höchster Exponent)", 1, 6, 3, key="pv_n")
        vz = st.radio("Leitkoeffizient", VORZEICHEN, horizontal=True, key="pv_a")
        a = 1 if vz == "positiv" else -1
        g, formel = FORMEN[n]
        st.latex(f"f(x) = {formel}" if a == 1 else f"f(x) = -({formel})")
        weg, li, re = wege(a, n)
        st.info(f"Grad {n} ist **{GERADE[n % 2]}**, Leitkoeffizient **{vz}** ⇒ **{weg}**\n\n"
                f"x → −∞: f(x) → {li}  \nx → +∞: f(x) → {re}")
    with c2:
        fig, ax = koordinatensystem(xr=(-5, 5), yr=(-5, 5), size=(4, 4))
        kurve(ax, lambda x: a * g(x), color=LILA)
        zeige(fig)


def probier_symmetrie():
    st.subheader("Probier es aus")
    c1, c2 = st.columns(2)
    with c1:
        exps = st.pills("Welche Exponenten kommen vor?", range(6), default=[2, 4], selection_mode="multi", key="ps_e",
                        format_func=lambda n: {0: "x⁰ (Zahl)", 1: "x¹", 2: "x²", 3: "x³", 4: "x⁴", 5: "x⁵"}[n])
        if not exps:
            st.warning("Wähle mindestens einen Exponenten.")
            return
        exps = sorted(exps, reverse=True)
        # abwechselnde Vorzeichen und kleine Vorfaktoren, damit die Kurven gut ins Bild passen
        faktor = {0: F(1), 1: F(1), 2: F(1), 3: F(1, 2), 4: F(1, 4), 5: F(1, 10)}
        terme = [(faktor[n] * (-1) ** i, n) for i, n in enumerate(exps)]
        st.latex(f"f(x) = {ptex(terme)}")
        s = symmetrie(exps)
        art = {SYM[0]: "alle gerade", SYM[1]: "alle ungerade", SYM[2]: "gemischt"}[s]
        (st.warning if s == SYM[2] else st.success)(f"Exponenten {', '.join(map(str, exps))}: {art} ⇒ **{s}**")
    with c2:
        fig, ax = koordinatensystem(xr=(-5, 5), yr=(-5, 5), size=(4, 4))
        kurve(ax, lambda x: sum(float(c) * x ** n for c, n in terme), color=LILA)
        zeige(fig)


def probier_pq():
    st.subheader("Probier es aus")
    c1, c2 = st.columns(2)
    with c1:
        p = st.slider("p", -6, 6, -2, key="pq_p")
        q = st.slider("q", -8, 10, -3, key="pq_q")
        st.latex(f"f(x) = {quad_tex(1, p, q)}")
        h, d = F(-p, 2), F(p * p, 4) - q
        st.latex(f"x = {ftex(h)} \\pm \\sqrt{{{ftex(h * h)} - {kl(q)}}} = {ftex(h)} \\pm \\sqrt{{{ftex(d)}}}")
        xs = []
        if d < 0:
            st.warning(f"Unter der Wurzel steht etwas Negatives ⇒ **{ANZAHL[2]}**")
        else:
            w = math.sqrt(d)
            xs = [float(h) - w, float(h) + w]
            zahl = lambda x: f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",").replace("-0", "0" if abs(x) < 0.005 else "-0")
            st.success(f"**{ANZAHL[1]}:** x = {zahl(xs[0])}" if d == 0 else
                       f"**{ANZAHL[0]}:** x₁ = {zahl(xs[0])} und x₂ = {zahl(xs[1])}")
        st.caption(f"y-Achsenabschnitt: (0 | {q}), das ist q.")
    with c2:
        fig, ax = koordinatensystem(xr=(-8, 8), yr=(-8, 10), size=(4.4, 4.9))
        kurve(ax, lambda x: x * x + p * x + q, color=ROT)
        ax.plot(xs, [0] * len(xs), "o", color=BLAU)
        ax.plot([0], [q], "s", color="#222", ms=5)
        zeige(fig)


def probier_linearfaktoren():
    st.subheader("Probier es aus")
    c1, c2 = st.columns(2)
    with c1:
        a = st.select_slider("a", options=[-2, -1, 1, 2], value=1, key="pl_a")
        x1 = st.slider("Nullstelle x₁", -5, 5, -1, key="pl_1")
        x2 = st.slider("Nullstelle x₂", -5, 5, 3, key="pl_2")
        st.markdown("**Linearfaktordarstellung**")
        st.latex(f"f(x) = {fact_tex(a, x1, x2)}")
        st.markdown("**Ausmultipliziert**")
        st.latex(f"f(x) = {quad_tex(a, -a * (x1 + x2), a * x1 * x2)}")
        st.caption("Achte darauf, wie sich in den Klammern das Vorzeichen umdreht.")
    with c2:
        fig, ax = koordinatensystem(yr=(-8, 8), size=(4, 5))
        kurve(ax, lambda x: a * (x - x1) * (x - x2), color=ROT)
        ax.plot([x1, x2], [0, 0], "o", color=BLAU)
        zeige(fig)


def probier_lage():
    st.subheader("Probier es aus")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("Die Parabel bleibt fest: $f(x) = x^2 - 2$. Verschiebe die Gerade g.")
        m = st.slider("Steigung von g", -3, 3, 1, key="pg_m")
        n = st.slider("y-Achsenabschnitt von g", -6, 5, 0, key="pg_n")
        st.latex(f"g(x) = {quad_tex(0, m, n)}")
        st.latex(f"{quad_tex(1, 0, -2)} = {quad_tex(0, m, n)} \\;\\Rightarrow\\; {quad_tex(1, -m, -2 - n)} = 0")
        d = F(m * m, 4) + 2 + n
        fall = PUNKTE[0 if d > 0 else 1 if d == 0 else 2]
        (st.warning if d < 0 else st.success)(
            f"Unter der Wurzel: $D = {ftex(d)}$ ⇒ **{fall}**")
        xs = [] if d < 0 else [m / 2 - math.sqrt(d), m / 2 + math.sqrt(d)]
    with c2:
        fig, ax = koordinatensystem(size=(4.4, 4.4))
        kurve(ax, lambda x: x * x - 2, color=ROT)
        kurve(ax, lambda x: m * x + n, color=BLAU)
        ax.plot(xs, [m * x + n for x in xs], "o", color="#222")
        zeige(fig)


def bild_schnitt():
    fig, ax = koordinatensystem(xr=(-3, 6), yr=(-5, 7), size=(4, 5))
    kurve(ax, lambda x: x * x - 2 * x - 3, color=ROT)
    kurve(ax, lambda x: x + 1, color=BLAU)
    ax.plot([4, -1], [5, 0], "o", color="#222")
    ax.text(4.2, 4.3, "(4 | 5)", fontsize=9)
    ax.text(-2.9, 0.4, "(−1 | 0)", fontsize=9)
    zeige(fig)


# =================================================================== LEICHT
def verlauf_leicht():
    st.header("Woher kommt der Graph, wohin geht er?")
    st.markdown("Eine **Polynomfunktion** besteht aus mehreren Teilen mit x, z. B. $f(x) = 2x^3 - 4x + 1$.\n\n"
                "Für den Verlauf ist **nur der Teil mit der höchsten Hochzahl** wichtig. Den Rest kannst du ignorieren.")
    c1, c2 = st.columns(2)
    c1.info("**Frage 1: Ist die höchste Hochzahl gerade oder ungerade?**\n\n"
            "- **gerade** (2, 4, 6): beide Enden gehen in **dieselbe** Richtung\n"
            "- **ungerade** (1, 3, 5): die Enden gehen in **verschiedene** Richtungen")
    c2.info("**Frage 2: Steht davor ein Plus oder ein Minus?**\n\n"
            "- **Plus**: **rechts** geht es nach **oben** ↗\n"
            "- **Minus**: **rechts** geht es nach **unten** ↘")
    st.success("**Beispiel:** $f(x) = 2x^3 - 4x + 1$\n\n"
               "1. Höchste Hochzahl: 3, ungerade → verschiedene Richtungen\n"
               "2. Davor steht +2 → rechts nach oben, also links nach unten\n\n"
               "**links unten → rechts oben**")
    st.divider()
    probier_verlauf()
    st.divider()
    st.subheader("So schreibt man das in Mathe")
    st.markdown("- $x \\to +\\infty$ heißt: Wir gehen ganz weit nach **rechts**.\n"
                "- $x \\to -\\infty$ heißt: Wir gehen ganz weit nach **links**.\n"
                "- $f(x) \\to +\\infty$ heißt: Der Graph geht dort nach **oben**.\n"
                "- $f(x) \\to -\\infty$ heißt: Der Graph geht dort nach **unten**.")


def symmetrie_leicht():
    st.header("Schau nur auf die Hochzahlen")
    c1, c2, c3 = st.columns(3)
    c1.success("**Alle gerade** (0, 2, 4, …)\n\n→ **achsensymmetrisch** zur y-Achse\n\nWie ein Schmetterling: links und rechts gleich.")
    c2.info("**Alle ungerade** (1, 3, 5, …)\n\n→ **punktsymmetrisch** zum Ursprung\n\nAuf den Kopf gedreht sieht es gleich aus.")
    c3.warning("**Gemischt**\n\n→ **keine Symmetrie**\n\nEine falsche Hochzahl reicht schon.")
    st.error("**Zwei Fallen:**\n\n"
             "- Eine Zahl **ohne x** hat die Hochzahl **0**, und 0 ist **gerade**: $3 = 3x^0$\n"
             "- Ein x **ohne Hochzahl** hat die Hochzahl **1**, also **ungerade**: $x = x^1$")
    st.markdown("| Funktion | Hochzahlen | Symmetrie |\n|---|---|---|\n"
                "| $10x^3$ | 3 | punktsymmetrisch |\n"
                "| $2x + 3$ | 1 und 0, gemischt | keine |\n"
                "| $x^4 - 2x^2 + 5$ | 4, 2 und 0 | achsensymmetrisch |\n"
                "| $x^3 + 2x^5 + 8x^4$ | 3, 5 und 4, gemischt | keine |")
    st.divider()
    probier_symmetrie()


def nullstellen_leicht():
    st.header("Wo trifft der Graph die Achsen?")
    c1, c2 = st.columns(2)
    c1.info("**y-Achse:** Das ist die **Zahl ohne x**.\n\n$x^2 + 3x - 2$ trifft die y-Achse bei $(0|-2)$.")
    c2.info("**x-Achse:** Das sind die **Nullstellen**.\n\nDafür setzt du die Funktion **gleich 0** und suchst x.")
    st.divider()
    st.subheader("Nullstellen: Welcher Weg passt?")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**Es stehen Klammern da**")
        st.latex("(x - 3)(x + 2) = 0")
        st.markdown("Mal ergibt nur 0, wenn **ein Teil 0** ist. Also Vorzeichen umdrehen:\n\n→ $x = 3$ und $x = -2$\n\n"
                    "Das heißt **Satz vom Nullprodukt**.")
    with c2:
        st.markdown("**Überall steckt ein x**")
        st.latex("x^2 - 5x = 0")
        st.markdown("Zieh ein x nach vorne:\n\n$x(x - 5) = 0$\n\n→ $x = 0$ und $x = 5$\n\nDie 0 nicht vergessen!")
    with c3:
        st.markdown("**Nur x² und eine Zahl**")
        st.latex("x^2 - 9 = 0")
        st.markdown("Zahl rüberbringen: $x^2 = 9$\n\nWelche Zahl mal sich selbst gibt 9?\n\n→ $x = 3$ **und** $x = -3$")
    st.divider()
    st.subheader("Alles da? Dann die pq-Formel als Kochrezept")
    st.latex(r"x^2 + {\color{#1f6fb2}p}x + {\color{#b5482f}q} = 0 \quad\Rightarrow\quad " + PQ)
    st.markdown("Beispiel: $x^2 - 6x + 5 = 0$\n\n"
                "1. **p und q ablesen** (mit Vorzeichen!): $p = -6$ und $q = 5$\n"
                "2. **p halbieren, Vorzeichen umdrehen:** $3$\n"
                "3. **Unter die Wurzel:** $3^2 - 5 = 4$, und $\\sqrt{4} = 2$\n"
                "4. **Einmal plus, einmal minus:** $3 + 2 = 5$ und $3 - 2 = 1$")
    st.warning("Vor $x^2$ darf keine Zahl stehen. Bei $2x^2 - 4x - 16 = 0$ teilst du zuerst alles durch 2.")
    st.divider()
    probier_pq()


def linearfaktor_leicht():
    st.header("Die Nullstellen in Klammern schreiben")
    st.latex(r"f(x) = a(x - {\color{#1f6fb2}x_1})(x - {\color{#b5482f}x_2})")
    st.markdown("$x_1$ und $x_2$ sind die **Nullstellen**. **a** ist die Zahl, die vor $x^2$ steht.")
    st.warning("**Wichtigster Trick:** In der Klammer steht immer das **umgedrehte Vorzeichen**.\n\n"
               "Nullstelle 3 → $(x - 3)$, Nullstelle −2 → $(x + 2)$, Nullstelle 0 → nur $x$")
    c1, c2 = st.columns(2)
    c1.success("**Ablesen:** $f(x) = 2(x - 3)(x + 1)$\n\n- a = 2 (keine Nullstelle!)\n- Nullstellen: 3 und −1")
    c2.success("**Zerlegen:** $f(x) = x^2 - 6x + 5$\n\n1. Nullstellen ausrechnen (pq-Formel): 5 und 1\n"
               "2. In Klammern schreiben: $f(x) = (x - 5)(x - 1)$")
    st.divider()
    probier_linearfaktoren()


def lage_leicht():
    st.header("Wo treffen sich zwei Graphen?")
    c1, c2 = st.columns([3, 2])
    with c1:
        st.markdown("Am Schnittpunkt haben beide Funktionen **denselben y-Wert**. Deshalb setzt man sie **gleich**.")
        st.markdown("Beispiel: $f(x) = x^2 - 2x - 3$ und $g(x) = x + 1$")
        st.markdown("**1. Gleichsetzen**")
        st.latex("x^2 - 2x - 3 = x + 1")
        st.markdown("**2. Alles nach links holen** (Vorzeichen drehen: aus $+x$ wird $-x$, aus $+1$ wird $-1$)")
        st.latex("x^2 - 3x - 4 = 0")
        st.markdown("**3. x ausrechnen** mit der pq-Formel: $x = 4$ und $x = -1$")
        st.markdown("**4. y ausrechnen:** x in die einfachere Funktion einsetzen: $g(4) = 5$ und $g(-1) = 0$")
        st.success("**5. Punkte aufschreiben:** $S_1(4|5)$ und $S_2(-1|0)$")
    with c2:
        bild_schnitt()
    st.subheader("Wie oft treffen sie sich?")
    st.markdown("Schau bei der pq-Formel auf die Zahl **unter der Wurzel** (sie heißt **D**):")
    c1, c2, c3 = st.columns(3)
    c1.success("**D größer als 0**\n\n2 Schnittpunkte")
    c2.info("**D genau 0**\n\n1 Berührpunkt")
    c3.warning("**D kleiner als 0**\n\nkein gemeinsamer Punkt")
    st.divider()
    probier_lage()


# =================================================================== SCHWER
def verlauf_schwer():
    st.markdown("**Polynomfunktion** (ganzrationale Funktion): Summe aus Potenzen von x, z. B. $f(x) = 2x^3 - 4x + 1$. "
                "**Grad** = höchster Exponent (3) · **Leitkoeffizient** = Zahl vor der höchsten Potenz (2) · "
                "**y-Achsenabschnitt** = Zahl ohne x (1)")
    st.markdown("Für den globalen Verlauf zählt **nur der Term mit dem höchsten Exponenten**:")
    st.markdown("| Grad | Leitkoeffizient | Verlauf | x → −∞ | x → +∞ |\n|---|---|---|---|---|\n" + "\n".join(
        f"| {GERADE[n % 2]} | {VORZEICHEN[a < 0]} | {wege(a, n)[0]} | f(x) → {wege(a, n)[1]} | f(x) → {wege(a, n)[2]} |"
        for n, a in ((2, 1), (2, -1), (3, 1), (3, -1))))
    st.error("**Falle:** Die höchste Potenz steht nicht immer vorne. Bei $f(x) = 4x^2 - 3x^5 + 1$ zählt $-3x^5$: "
             "Grad 5 ungerade, −3 negativ ⇒ links oben → rechts unten.")
    st.divider()
    probier_verlauf()


def symmetrie_schwer():
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**Nur gerade Exponenten**\n\nachsensymmetrisch zur y-Achse")
        st.latex("f(-x) = f(x)")
    with c2:
        st.markdown("**Nur ungerade Exponenten**\n\npunktsymmetrisch zum Ursprung")
        st.latex("f(-x) = -f(x)")
    with c3:
        st.markdown("**Gemischt**\n\nkeine Symmetrie zur y-Achse oder zum Ursprung")
    st.error("**Typische Fehler:** Eine Zahl ohne x zählt als $x^0$, also gerade · $x = x^1$ ist ungerade · "
             "Klammern zuerst ausmultiplizieren: $x(x^2 - 4) = x^3 - 4x$ ist punktsymmetrisch")
    st.subheader("Rechnerischer Nachweis")
    st.markdown("−x einsetzen. Gerade Exponenten schlucken das Minus, ungerade behalten es.")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.latex(r"\begin{aligned} f(x) &= x^4 - 2x^2 \\ f(-x) &= x^4 - 2x^2 \\ &= f(x) \end{aligned}")
        st.caption("achsensymmetrisch zur y-Achse")
    with c2:
        st.latex(r"\begin{aligned} f(x) &= x^3 - 5x \\ f(-x) &= -x^3 + 5x \\ &= -f(x) \end{aligned}")
        st.caption("punktsymmetrisch zum Ursprung")
    with c3:
        st.latex(r"\begin{aligned} f(x) &= x^2 + 4x \\ f(-x) &= x^2 - 4x \\ &\neq f(x),\; \neq -f(x) \end{aligned}")
        st.caption("keine Symmetrie")
    st.divider()
    probier_symmetrie()


def nullstellen_schwer():
    st.subheader("y-Achsenabschnitt: x = 0 einsetzen")
    st.markdown("$f(x) = ax^2 + bx + c$ ⇒ $(0|c)$. In anderen Formen ausrechnen: "
                "$f(x) = 2(x - 1)(x + 3)$ ⇒ $f(0) = 2 \\cdot (-1) \\cdot 3 = -6$ ⇒ $(0|-6)$")
    st.divider()
    st.subheader("Nullstellen: f(x) = 0, aber welcher Weg?")
    st.markdown("| So sieht die Gleichung aus | Beispiel | Weg |\n|---|---|---|\n"
                "| schon ein Produkt | $(x - 4)(x + 1) = 0$ | Satz vom Nullprodukt |\n"
                "| kein c | $2x^2 + 8x = 0$ | x ausklammern, dann Nullprodukt |\n"
                "| kein bx | $2x^2 - 18 = 0$ | umformen und Wurzel ziehen |\n"
                "| alles da | $x^2 - 6x + 5 = 0$ | pq-Formel |")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**Satz vom Nullprodukt**\n\nEin Produkt ist genau dann 0, wenn mindestens ein Faktor 0 ist.")
        st.latex(r"\begin{aligned} 2x^2 + 8x &= 0 \\ 2x(x + 4) &= 0 \\ x_1 = 0,\; x_2 &= -4 \end{aligned}")
    with c2:
        st.markdown("**Umformen und Wurzel ziehen**\n\nGeht auch mit Klammer: $(x-1)^2 = 9$ ⇒ $x - 1 = \\pm 3$.")
        st.latex(r"\begin{aligned} 2x^2 - 18 &= 0 \\ x^2 &= 9 \\ x_{1,2} &= \pm 3 \end{aligned}")
    with c3:
        st.markdown("**pq-Formel**\n\nVor $x^2$ muss 1 stehen, sonst zuerst durch a teilen.")
        st.latex(PQ)
        st.latex(r"x = 3 \pm \sqrt{9 - 5} = 3 \pm 2")
    st.markdown("**Diskriminante D** (Zahl unter der Wurzel): D > 0 ⇒ 2 Nullstellen · D = 0 ⇒ 1 doppelte Nullstelle · "
                "D < 0 ⇒ keine Nullstelle")
    st.error("**Typische Fehler:** p und q ohne Vorzeichen abgelesen · nicht durch a geteilt · durch x geteilt statt "
             "ausgeklammert (dann fehlt x = 0) · das ± vergessen")
    st.divider()
    probier_pq()


def linearfaktor_schwer():
    st.latex("f(x) = a(x - x_1)(x - x_2)")
    st.markdown("$x_1$ und $x_2$ sind die Nullstellen, a ist die Zahl vor $x^2$. **Vorzeichen drehen sich um:** "
                "Nullstelle −1 ⇒ Faktor $(x + 1)$, Nullstelle 0 ⇒ Faktor $x$.")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Zerlegen")
        st.markdown("$f(x) = 2x^2 - 4x - 6$\n\n"
                    "1. Null setzen, durch a = 2 teilen: $x^2 - 2x - 3 = 0$\n"
                    "2. pq-Formel: $x = 1 \\pm \\sqrt{1 + 3} = 1 \\pm 2$ ⇒ 3 und −1\n"
                    "3. Einsetzen, **a wieder davor**: $f(x) = 2(x - 3)(x + 1)$")
    with c2:
        st.subheader("Sonderfälle")
        st.markdown("- Eine doppelte Nullstelle: $x^2 - 10x + 25 = (x - 5)^2$\n"
                    "- Kein c: $x^2 + 7x = x(x + 7)$\n"
                    "- Binomische Formel: $x^2 - 16 = (x - 4)(x + 4)$\n"
                    "- Keine Nullstelle ⇒ Zerlegung **nicht möglich**")
    st.error("**Typische Fehler:** a vergessen ($2x^2 - 8 = 2(x-2)(x+2)$, nicht $(x-2)(x+2)$) · Vorzeichen nicht umgedreht")
    st.divider()
    probier_linearfaktoren()


def lage_schwer():
    c1, c2 = st.columns([3, 2])
    with c1:
        st.subheader("Rezept")
        st.markdown("1. **Gleichsetzen:** $f(x) = g(x)$\n2. **Alles auf eine Seite** bringen (= 0)\n"
                    "3. **x ausrechnen** (pq-Formel, Ausklammern oder Umformen)\n"
                    "4. **y ausrechnen:** jedes x in f oder g einsetzen\n5. **Punkte aufschreiben**")
        st.markdown("**Beispiel:** $f(x) = x^2 - 2x - 3$ und $g(x) = x + 1$")
        st.latex(r"\begin{aligned} x^2 - 2x - 3 &= x + 1 \\ x^2 - 3x - 4 &= 0 \\ x &= 1{,}5 \pm \sqrt{2{,}25 + 4} = 1{,}5 \pm 2{,}5 \end{aligned}")
        st.markdown("$x_1 = 4$, $x_2 = -1$, $g(4) = 5$, $g(-1) = 0$ ⇒ $S_1(4|5)$ und $S_2(-1|0)$")
    with c2:
        bild_schnitt()
    st.markdown("| Diskriminante | Gemeinsame Punkte | Die Gerade heißt |\n|---|---|---|\n"
                "| D > 0 | 2 Schnittpunkte | Sekante |\n| D = 0 | 1 Berührpunkt | Tangente |\n"
                "| D < 0 | keine | Passante |")
    st.info("**Zwei Parabeln** gehen genauso. Fällt $x^2$ beim Umformen weg, bleibt eine einfache Gleichung ohne pq-Formel.")
    st.error("**Typische Fehler:** y-Werte vergessen (gefragt sind Punkte!) · Vorzeichen beim Rüberbringen nicht gedreht · "
             "bei $-x^2$ nicht durch −1 geteilt")
    st.divider()
    probier_lage()
