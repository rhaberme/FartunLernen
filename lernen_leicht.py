"""Lernseite – Stufe LEICHT: sehr einfache Erklärungen in kleinen Schritten."""
import matplotlib.pyplot as plt
import streamlit as st

from mathe import BLAU, GRUEN, ROT, koordinatensystem, kurve, lin_tex, spf_tex


def _zeige(fig):
    st.pyplot(fig, width="content")
    plt.close(fig)


def seite_lernen_leicht():
    st.title("Lernen – leicht erklärt")
    st.caption("Schritt für Schritt, ganz ohne Fachchinesisch. Wenn das sitzt, stell oben links auf **Schwer**.")
    t1, t2, t3 = st.tabs(["Lineare Funktionen", "Quadratische Funktionen", "Potenzgesetze"])

    # ------------------------------------------------------------ linear
    with t1:
        st.header("Eine lineare Funktion ist einfach eine gerade Linie ")
        st.latex(r"f(x) = {\color{#1f6fb2} m}\cdot x + {\color{#b5482f} b}")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("Es gibt nur **zwei wichtige Zahlen**:")
            st.markdown("**b = der Startpunkt.** Hier trifft die Linie die y-Achse (die senkrechte Achse).")
            st.markdown("**m = wie steil die Linie ist.** Das ist eine Treppe: "
                        "**1 Schritt nach rechts**, dann **m Schritte hoch**.")
            st.markdown("- m ist **positiv** (+) → es geht **bergauf** ↗\n- m ist **negativ** (−) → es geht **bergab** ↘")
            st.success("**Beispiel:** $f(x) = 2x + 1$\n\n"
                       "- b = 1 → Start bei 1 auf der y-Achse\n"
                       "- m = 2 → 1 nach rechts, 2 hoch\n"
                       "- Das immer wiederholen, dann Punkte verbinden ")
        with c2:
            fig, ax = koordinatensystem(xr=(-3, 4), yr=(-2, 8), size=(4, 5))
            kurve(ax, lambda x: 2 * x + 1)
            ax.plot([0], [1], "o", color=ROT, ms=8)
            for s in range(3):
                ax.plot([s, s + 1, s + 1], [1 + 2 * s, 1 + 2 * s, 3 + 2 * s], color=GRUEN, lw=2)
            ax.text(0.2, 0.3, "Start (b)", color=ROT, fontsize=9)
            ax.text(1.6, 2, "1 rechts,\n2 hoch", color=GRUEN, fontsize=8)
            _zeige(fig)

        st.divider()
        st.subheader("Probier es aus")
        c1, c2 = st.columns(2)
        with c1:
            m = st.slider("m (Steilheit)", -3, 3, 1, key="ll_m")
            b = st.slider("b (Startpunkt)", -4, 4, 0, key="ll_b")
            st.latex(f"f(x) = {lin_tex(m, b)}")
            if m == 0:
                st.info("m = 0 → die Linie ist **flach** (waagerecht).")
            else:
                st.info(f"Start bei **{b}**. Dann 1 nach rechts und **{abs(m)} {'hoch' if m > 0 else 'runter'}**.")
        with c2:
            fig, ax = koordinatensystem(size=(4, 4))
            kurve(ax, lambda x: m * x + b)
            ax.plot([0], [b], "o", color=ROT, ms=7)
            _zeige(fig)

        st.divider()
        c1, c2, c3 = st.columns(3)
        with c1:
            st.subheader("Einen Wert ausrechnen")
            st.markdown("Für **x** einfach die Zahl einsetzen.\n\n$f(x) = 2x + 1$, was ist $f(3)$?\n\n"
                        "$2 \\cdot 3 + 1 = 7$ ")
        with c2:
            st.subheader("Nullstelle")
            st.markdown("Wo trifft die Linie die **x-Achse**? Dort ist y = 0.\n\n"
                        "$x - 4 = 0$ → $+4$ rechnen → $x = 4$ ")
        with c3:
            st.subheader("Gleichung aus 2 Punkten")
            st.markdown("A(1|3) und B(2|5):\n\n"
                        "1. Wie viel **hoch**? 5 − 3 = **2**\n2. Wie viel **rechts**? 2 − 1 = **1**\n"
                        "3. m = 2 : 1 = **2**\n4. A einsetzen: 3 = 2·1 + b → **b = 1**")

    # ------------------------------------------------------------ quadratisch
    with t2:
        st.header("Eine quadratische Funktion ist ein „U“ – die Parabel ")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("Erkennst du an **x²** (x hoch 2).")
            st.markdown("**Die Zahl vor dem x² entscheidet:**\n"
                        "- **plus** → U nach **oben** offen (wie ein lachender Mund)\n"
                        "- **minus** → U nach **unten** offen (wie ein trauriger Mund)")
            st.markdown("Der **Scheitelpunkt S** ist die **Spitze** des U – "
                        "der tiefste (oder höchste) Punkt.")
            st.markdown("Die **Nullstellen** sind die Punkte, wo das U die **x-Achse** trifft.")
        with c2:
            fig, ax = koordinatensystem(xr=(-4, 4), yr=(-4, 5), size=(4, 4.5))
            kurve(ax, lambda x: x * x - 3, color=ROT)
            kurve(ax, lambda x: -x * x + 4, color=BLAU)
            ax.plot([0, 0], [-3, 4], "o", color="k")
            ax.text(0.2, -3.6, "S (tiefster Punkt)", fontsize=8, color=ROT)
            ax.text(0.2, 4.3, "S (höchster Punkt)", fontsize=8, color=BLAU)
            ax.text(2.1, 2.2, "plus → ∪", fontsize=9, color=ROT)
            ax.text(-3.9, 0.4, "minus → ∩", fontsize=9, color=BLAU)
            _zeige(fig)

        st.divider()
        st.subheader("Den Scheitelpunkt ablesen")
        st.latex(r"f(x) = (x - {\color{#1f6fb2} d})^2 + {\color{#b5482f} e} \qquad\Rightarrow\qquad S({\color{#1f6fb2} d}\,|\,{\color{#b5482f} e})")
        st.warning("**Wichtigster Trick:** Die Zahl **in der Klammer** bekommt das **umgedrehte Vorzeichen**. "
                   "Die Zahl **hinten** bleibt, wie sie ist.")
        st.markdown("| Funktion | Klammer | hinten | Scheitelpunkt |\n|---|---|---|---|\n"
                    "| $(x - 2)^2 + 3$ | −2 → **2** | **3** | $S(2\\,|\\,3)$ |\n"
                    "| $(x + 1)^2 - 4$ | +1 → **−1** | **−4** | $S(-1\\,|\\,-4)$ |\n"
                    "| $x^2 + 5$ | keine → **0** | **5** | $S(0\\,|\\,5)$ |")
        c1, c2 = st.columns(2)
        with c1:
            d = st.slider("Zahl d (links/rechts)", -4, 4, 2, key="lq_d")
            e = st.slider("Zahl e (hoch/runter)", -4, 4, -1, key="lq_e")
            st.latex(f"f(x) = {spf_tex(1, d, e)} \\quad\\Rightarrow\\quad S({d}|{e})")
        with c2:
            fig, ax = koordinatensystem(size=(4, 4))
            kurve(ax, lambda x: (x - d) ** 2 + e, color=ROT)
            ax.plot([d], [e], "o", color=BLAU, ms=7)
            _zeige(fig)

        st.divider()
        c1, c2, c3 = st.columns(3)
        with c1:
            st.subheader("y-Achse")
            st.markdown("In $x^2 + 3x {\\color{#b5482f} - 2}$ ist die **Zahl ohne x** der Schnitt mit der y-Achse: "
                        "$(0|-2)$")
        with c2:
            st.subheader("Nullstellen aus Klammern")
            st.markdown("$(x - 3)(x + 2) = 0$\n\nJede Klammer = 0, **Vorzeichen umdrehen**:\n\n"
                        "→ $x = 3$ und $x = -2$ ")
        with c3:
            st.subheader("x² = Zahl")
            st.markdown("$x^2 = 9$\n\nWelche Zahl mal sich selbst gibt 9?\n\n"
                        "→ $x = 3$ **und** $x = -3$ (Minus nicht vergessen!)")

        with st.expander("Die pq-Formel als Kochrezept"):
            st.markdown("Für $x^2 + {\\color{#1f6fb2}p}x + {\\color{#b5482f}q} = 0$. Beispiel: $x^2 - 6x + 5 = 0$")
            st.markdown("1. **p und q ablesen** (mit Vorzeichen!): $p = -6$, $q = 5$\n"
                        "2. **p halbieren** und Vorzeichen umdrehen: $-\\frac{p}{2} = 3$\n"
                        "3. **Unter die Wurzel:** $(\\frac{p}{2})^2 - q = 9 - 5 = 4$ → $\\sqrt{4} = 2$\n"
                        "4. **Plus und minus:** $3 + 2 = 5$ und $3 - 2 = 1$ ")
            st.latex(r"x = -\frac{p}{2} \pm \sqrt{\left(\frac{p}{2}\right)^2 - q}")

    # ------------------------------------------------------------ Potenzen
    with t3:
        st.header("Potenzen = Malnehmen abkürzen ")
        st.latex(r"2^3 = 2 \cdot 2 \cdot 2 = 8")
        st.markdown("Die **kleine Zahl oben** (Hochzahl) sagt: **so oft** malnehmen.")
        st.divider()
        st.subheader("Die 3 wichtigsten Regeln")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.success("### Mal → Hochzahlen **plus**")
            st.latex(r"x^2 \cdot x^3 = x^{2+3} = x^5")
            st.caption("Warum? (x·x) · (x·x·x) = 5 x'e")
        with c2:
            st.info("### Geteilt → Hochzahlen **minus**")
            st.latex(r"x^5 : x^2 = x^{5-2} = x^3")
            st.caption("Warum? 2 x'e kürzen sich weg.")
        with c3:
            st.warning("### Klammer hoch → Hochzahlen **mal**")
            st.latex(r"(x^2)^3 = x^{2\cdot3} = x^6")
            st.caption("Warum? x² · x² · x² = 6 x'e")
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Merksätze")
            st.markdown("- **Hoch 0 ist immer 1:** $5^0 = 1$, $x^0 = 1$\n"
                        "- **Hoch 1 ändert nichts:** $x^1 = x$\n"
                        "- **10 hoch n = 1 mit n Nullen:** $10^3 = 1000$")
        with c2:
            st.subheader("Achtung, Falle! ")
            st.markdown("Bei **Plus** darfst du **nichts** zusammenrechnen:\n\n"
                        "$x^2 + x^3$ bleibt $x^2 + x^3$  (nicht $x^5$!)")
