"""Mathe-Lernapp: Lernen · Quiz · Aufgaben  —  Start: streamlit run app.py"""
import math
import random
from fractions import Fraction as F
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st

from lernen_leicht import seite_lernen_leicht
from mathe import (AUFGABEN, AUFGABEN_LEICHT, BLAU, GRUEN, ROT, fact_tex, ftex, koordinatensystem, kurve, lin_tex, parse,
                   poly_tex, spf_tex)
from quiz_fragen import FRAGEN, FRAGEN_LEICHT

st.set_page_config(page_title="Mathe – Klassenarbeit", layout="wide")


def leicht():
    return st.session_state.get("level", "Leicht") == "Leicht"


def aufg():
    return AUFGABEN_LEICHT if leicht() else AUFGABEN


def level_gewechselt():
    for k in ("quiz", "aufgabe"):
        st.session_state.pop(k, None)
    st.session_state.a_typ = "Zufall"


def zeige(fig):
    st.pyplot(fig, width="content")
    plt.close(fig)


# =================================================================== LERNEN
def seite_lernen():
    if leicht():
        seite_lernen_leicht()
        return
    st.title("Lernen")
    st.caption("Alles für die Klassenarbeit – mit Reglern zum Ausprobieren.")
    t1, t2, t3 = st.tabs(["Lineare Funktionen", "Quadratische Funktionen", "Potenzgesetze"])

    # ---------------------------------------------------------- linear
    with t1:
        st.latex(r"f(x) = m\cdot x + b")
        st.markdown("**m** = Steigung (m > 0 steigt, m < 0 fällt, m = 0 waagerecht) · "
                    "**b** = y-Achsenabschnitt, Schnittpunkt mit der y-Achse $(0|b)$")
        c1, c2 = st.columns([1, 1])
        with c1:
            st.subheader("Ausprobieren")
            m = st.select_slider("Steigung m", options=[-3, -2, -1.5, -1, -2 / 3, -0.5, -1 / 3, 0, 1 / 3, 0.5,
                                                        2 / 3, 1, 1.5, 2, 3], value=2 / 3,
                                 format_func=lambda v: ftex(F(v).limit_denominator(6)).replace("\\frac{", "").replace("}{", "/").replace("}", ""))
            b = st.slider("y-Achsenabschnitt b", -5, 5, 1)
            mf = F(m).limit_denominator(6)
            st.latex(f"f(x) = {lin_tex(mf, b)}")
            st.info(f"**Zeichnen:** Starte bei $(0|{b})$. Gehe **{mf.denominator} nach rechts** und "
                    f"**{abs(mf.numerator)} nach {'oben' if mf >= 0 else 'unten'}**. Verbinden – fertig.")
        with c2:
            fig, ax = koordinatensystem()
            kurve(ax, lambda x: m * x + b)
            ax.plot([0], [b], "o", color=ROT)
            dx, dy = mf.denominator, mf.numerator
            ax.plot([0, dx, dx], [b, b, b + dy], "--", color=GRUEN, lw=1.6)
            ax.text(dx / 2, b - 0.45 if dy >= 0 else b + 0.2, f"{dx} →", color=GRUEN, ha="center", fontsize=9)
            ax.text(dx + 0.15, b + dy / 2, f"{abs(dy)} {'↑' if dy >= 0 else '↓'}", color=GRUEN, fontsize=9)
            zeige(fig)

        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Gleichung aus 2 Punkten")
            st.latex(r"m = \frac{y_2 - y_1}{x_2 - x_1}")
            st.markdown("Dann **einen Punkt** in $y = mx + b$ einsetzen und nach **b** auflösen.")
            with st.expander("Beispiel: P(1|3), Q(3|7)"):
                st.latex(r"m = \frac{7-3}{3-1} = \frac{4}{2} = 2")
                st.latex(r"3 = 2\cdot 1 + b \;\Rightarrow\; b = 1 \;\Rightarrow\; f(x) = 2x + 1")
        with c2:
            st.subheader("Gleichung aus 1 Punkt + Steigung")
            st.latex(r"b = y - m\cdot x")
            st.markdown("**Parallele** Geraden haben **dieselbe Steigung**.")
            with st.expander("Beispiel: m = −3, P(2|1)"):
                st.latex(r"1 = -3\cdot 2 + b \;\Rightarrow\; 1 = -6 + b \;\Rightarrow\; b = 7")
                st.latex(r"f(x) = -3x + 7")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Nullstelle")
            st.markdown("$f(x) = 0$ setzen und nach x auflösen: $2x - 6 = 0 \\Rightarrow x = 3$")
        with c2:
            st.subheader("Punktprobe")
            st.markdown("x einsetzen und schauen, ob y herauskommt: P(4|2) auf $f(x) = 2x - 6$? "
                        "$2\\cdot4-6 = 2$ ")

    # ---------------------------------------------------------- quadratisch
    with t2:
        st.subheader("Die 3 Darstellungsformen")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("**Allgemeine Form**")
            st.latex(r"f(x) = ax^2 + bx + c")
            st.caption("c = y-Achsenabschnitt (0|c)")
        with c2:
            st.markdown("**Scheitelpunktform**")
            st.latex(r"f(x) = a(x - d)^2 + e")
            st.caption("Scheitelpunkt S(d|e) — Achtung: (x + 3)² ⇒ d = −3")
        with c3:
            st.markdown("**Faktorisierte Form**")
            st.latex(r"f(x) = a(x - x_1)(x - x_2)")
            st.caption("Nullstellen x₁ und x₂ — (x + 2) ⇒ x = −2")
        st.markdown("**a > 0** nach oben offen ∪ · **a < 0** nach unten offen ∩ · "
                    "**|a| > 1** gestreckt (schmaler) · **|a| < 1** gestaucht (breiter) · a = 1 Normalparabel")

        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Ausprobieren")
            a = st.select_slider("a (Öffnung/Streckung)", options=[-2, -1, -0.5, 0.5, 1, 2], value=1)
            d = st.slider("d (Verschiebung nach rechts/links)", -4, 4, 1)
            e = st.slider("e (Verschiebung nach oben/unten)", -5, 5, -4)
            af = F(a).limit_denominator(2)
            st.markdown("**Scheitelpunktform**")
            st.latex(f"f(x) = {spf_tex(af, d, e)} \\qquad S({d}|{e})")
            st.markdown("**Allgemeine Form** (ausmultipliziert)")
            st.latex(f"f(x) = {poly_tex((af, 'x^2'), (-2 * af * d, 'x'), (af * d * d + e, ''))}")
            st.markdown("**Faktorisierte Form**")
            k = F(-e) / af  # (x-d)^2 = k
            if k < 0:
                st.warning("Keine Nullstellen ⇒ keine faktorisierte Form (Parabel berührt die x-Achse nicht).")
            elif k == 0:
                st.latex(f"f(x) = {fact_tex(af, d, d)} \\qquad x = {d}")
            else:
                r = math.sqrt(k)
                if abs(r - round(r)) < 1e-9:
                    x1, x2 = d - round(r), d + round(r)
                    st.latex(f"f(x) = {fact_tex(af, x1, x2)} \\qquad x_1 = {x1},\\; x_2 = {x2}")
                else:
                    st.latex(f"x_{{1,2}} = {d} \\pm \\sqrt{{{ftex(k)}}} \\approx {d - r:.2f}\\,;\\; {d + r:.2f}")
        with c2:
            fig, ax = koordinatensystem(yr=(-6, 6))
            kurve(ax, lambda x: a * (x - d) ** 2 + e, color=ROT)
            ax.plot([d], [e], "o", color=BLAU)
            ax.annotate(f"S({d}|{e})", (d, e), textcoords="offset points", xytext=(6, -12 if a > 0 else 6),
                        color=BLAU, fontsize=9)
            zeige(fig)

        st.divider()
        st.subheader("Umwandeln")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Allgemein → Scheitelpunktform: quadratische Ergänzung**")
            st.latex(r"\begin{aligned} x^2 - 6x + 5 &= x^2 - 6x \;{\color{red}+\,3^2 - 3^2}\; + 5 \\ "
                     r"&= (x-3)^2 - 9 + 5 \\ &= (x-3)^2 - 4 \quad\Rightarrow S(3|-4)\end{aligned}")
            st.caption("Hälfte der Zahl vor dem x, quadrieren, addieren und wieder abziehen. "
                       "Bei a ≠ 1 erst a aus den x-Termen ausklammern! Schnellweg: x_S = −b/(2a), y_S = f(x_S)")
        with c2:
            st.markdown("**Scheitel/Faktorisiert → Allgemein: ausmultiplizieren**")
            st.latex(r"(x-3)^2 - 4 = x^2 - 6x + 9 - 4 = x^2 - 6x + 5")
            st.latex(r"(x-1)(x-5) = x^2 - 5x - x + 5 = x^2 - 6x + 5")
            st.caption("Binomische Formeln: (x ± d)² = x² ± 2dx + d²")

        st.divider()
        st.subheader("Nullstellen berechnen: f(x) = 0")
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**pq-Formel** (nur wenn a = 1 → sonst erst durch a teilen)")
            st.latex(r"x^2 + px + q = 0 \;\Rightarrow\; x_{1,2} = -\frac{p}{2} \pm \sqrt{\left(\frac{p}{2}\right)^2 - q}")
        with c2:
            st.markdown("**abc-Formel** (Mitternachtsformel)")
            st.latex(r"ax^2 + bx + c = 0 \;\Rightarrow\; x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}")
        st.markdown("**Unter der Wurzel:** > 0 → 2 Nullstellen · = 0 → 1 Nullstelle · < 0 → keine Nullstelle")
        st.markdown("**Abkürzungen:** kein c → **x ausklammern** ($2x^2-8x = 2x(x-4)$ ⇒ 0; 4) · "
                    "kein b → **Wurzel ziehen** ($x^2 = 9$ ⇒ ±3) · Scheitelform → $(x-3)^2 = 4$ ⇒ $x - 3 = \\pm 2$")
        with st.expander("Beispiel komplett: x² − 6x + 5 = 0"):
            st.latex(r"p = -6,\; q = 5:\quad x = 3 \pm \sqrt{9 - 5} = 3 \pm 2 \;\Rightarrow\; x_1 = 1,\; x_2 = 5")
            st.latex(r"\Rightarrow f(x) = (x-1)(x-5)")

    # ---------------------------------------------------------- Potenzen
    with t3:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Die 5 Gesetze")
            st.markdown("| Regel | Beispiel |\n|---|---|\n"
                        "| $a^m \\cdot a^n = a^{m+n}$ | $x^3 \\cdot x^4 = x^7$ |\n"
                        "| $a^m : a^n = a^{m-n}$ | $x^8 : x^5 = x^3$ |\n"
                        "| $(a^m)^n = a^{m\\cdot n}$ | $(x^2)^5 = x^{10}$ |\n"
                        "| $a^n \\cdot b^n = (a b)^n$ | $2^3 \\cdot 5^3 = 10^3 = 1000$ |\n"
                        "| $a^n : b^n = (a : b)^n$ | $6^4 : 3^4 = 2^4 = 16$ |")
        with c2:
            st.subheader("Sonderfälle")
            st.markdown("| Regel | Beispiel |\n|---|---|\n"
                        "| $a^0 = 1$ | $7^0 = 1$ |\n"
                        "| $a^{-n} = \\frac{1}{a^n}$ | $2^{-3} = \\frac{1}{8}$ |\n"
                        "| $a^{\\frac{1}{n}} = \\sqrt[n]{a}$ | $9^{\\frac{1}{2}} = \\sqrt{9} = 3$ |\n"
                        "| $a^{\\frac{m}{n}} = \\sqrt[n]{a^m}$ | $8^{\\frac{2}{3}} = (\\sqrt[3]{8})^2 = 4$ |")
        st.error("**Typische Fehler:** $x^2 + x^3 \\neq x^5$ (bei **Plus** nichts zusammenfassen!) · "
                 "$(a+b)^2 \\neq a^2 + b^2$ · $-3^2 = -9$, aber $(-3)^2 = 9$ · "
                 "$a^{-2} \\neq -a^2$ · $(2x)^3 = 8x^3$ (Zahl **auch** potenzieren)")
        with st.expander("Beispiel: (3x²y)² · x⁻³ vereinfachen"):
            st.latex(r"(3x^2y)^2 \cdot x^{-3} = 9x^4y^2 \cdot x^{-3} = 9x^{4-3}y^2 = 9xy^2")


# =================================================================== QUIZ
def neues_quiz(themen, anzahl):
    pool = [f for f in (FRAGEN_LEICHT if leicht() else FRAGEN) if f["thema"] in themen]
    auswahl = random.sample(pool, min(anzahl, len(pool)))
    for f in auswahl:
        f["_opts"] = random.sample(f["optionen"], len(f["optionen"]))
    st.session_state.quiz = auswahl
    st.session_state.quiz_id = random.randint(0, 10 ** 9)
    st.session_state.quiz_fertig = False


def seite_quiz():
    st.title("Quiz – " + ("leicht" if leicht() else "schwer"))
    themen_alle = ["Lineare Funktionen", "Quadratische Funktionen", "Potenzgesetze"]
    c1, c2, c3 = st.columns([3, 1, 1])
    themen = c1.multiselect("Themen", themen_alle, default=themen_alle)
    anzahl = c2.number_input("Fragen", 5, 30, 10)
    c3.write("")
    if c3.button("Neues Quiz", width="stretch") or "quiz" not in st.session_state:
        neues_quiz(themen or themen_alle, anzahl)

    quiz, qid = st.session_state.quiz, st.session_state.quiz_id
    with st.form(f"quiz_{qid}"):
        for i, f in enumerate(quiz):
            st.markdown(f"**{i + 1}. {f['frage']}**")
            st.radio("Antwort", f["_opts"], index=None, key=f"q_{qid}_{i}", label_visibility="collapsed")
            if st.session_state.quiz_fertig:
                wahl = st.session_state.get(f"q_{qid}_{i}")
                if wahl == f["optionen"][0]:
                    st.success(f"Richtig! {f['erklaerung']}")
                else:
                    st.error(f"Richtig wäre: {f['optionen'][0]}  \n{f['erklaerung']}")
            st.write("")
        abgabe = st.form_submit_button("Auswerten ", type="primary")
    if abgabe:
        st.session_state.quiz_fertig = True
        st.rerun()
    if st.session_state.quiz_fertig:
        richtig = sum(st.session_state.get(f"q_{qid}_{i}") == f["optionen"][0] for i, f in enumerate(quiz))
        quote = richtig / len(quiz)
        msg = f"**{richtig} von {len(quiz)} richtig ({quote:.0%})**"
        if quote >= 0.8:
            st.balloons()
            st.success(msg + " — super, du bist bereit! ")
        elif quote >= 0.5:
            st.warning(msg + " — gut! Schau dir die Fehler oben nochmal an.")
        else:
            st.error(msg + " — wiederhole die Lernseite und probier es nochmal.")


# =================================================================== AUFGABEN
def thema_gewechselt():
    st.session_state.a_typ = "Zufall"
    neue_aufgabe()


def neue_aufgabe():
    thema, typ = st.session_state.a_thema, st.session_state.a_typ
    AUFGABEN = aufg()
    if typ not in AUFGABEN[thema]:
        typ = "Zufall"
    gen = AUFGABEN[thema][typ] if typ != "Zufall" else random.choice(list(AUFGABEN[thema].values()))
    st.session_state.aufgabe = gen()
    st.session_state.aufgabe_id = random.randint(0, 10 ** 9)
    st.session_state.geprueft = False


def seite_aufgaben():
    st.title("Aufgaben – " + ("leicht" if leicht() else "schwer"))
    st.caption("Unendlich viele Übungsaufgaben – jedes Mal neue Zahlen. Rechne auf Papier, trage das Ergebnis ein.")
    st.session_state.setdefault("punkte", [0, 0])
    AUFGABEN = aufg()

    c1, c2, c3 = st.columns([2, 2, 1])
    thema = c1.selectbox("Thema", list(AUFGABEN), key="a_thema", on_change=thema_gewechselt)
    c2.selectbox("Aufgabentyp", ["Zufall"] + list(AUFGABEN[thema]), key="a_typ", on_change=neue_aufgabe)
    r, g = st.session_state.punkte
    c3.metric("Richtig", f"{r} / {g}")
    if "aufgabe" not in st.session_state:
        neue_aufgabe()

    auf, aid = st.session_state.aufgabe, st.session_state.aufgabe_id
    with st.container(border=True):
        st.markdown(f"### {auf['text']}")
        cols = st.columns([1, 1]) if auf.get("plot") else [st.container()]
        if auf.get("plot"):
            with cols[1]:
                zeige(auf["plot"]())
        with cols[0]:
            with st.form(f"form_{aid}"):
                eingaben = [st.text_input(lbl, key=f"in_{aid}_{i}", placeholder="z. B. -3 oder 1/2")
                            for i, (lbl, _) in enumerate(auf["felder"])]
                pruefen = st.form_submit_button("Prüfen ", type="primary")
            if pruefen:
                werte = [parse(e) for e in eingaben]
                soll = [w for _, w in auf["felder"]]
                if None in werte:
                    st.warning("Bitte alle Felder mit einer Zahl ausfüllen (z. B. -3, 0,5 oder 1/2).")
                else:
                    ok = sorted(werte) == sorted(soll) if auf.get("ungeordnet") else werte == soll
                    if not st.session_state.geprueft:
                        st.session_state.punkte[1] += 1
                        st.session_state.punkte[0] += int(ok)
                        st.session_state.geprueft = True
                    if ok:
                        st.success("Richtig! Weiter so.")
                    else:
                        if auf.get("ungeordnet"):
                            st.error("Leider nicht richtig. Schau dir den Lösungsweg an.")
                        else:
                            falsch = [lbl for (lbl, w), x in zip(auf["felder"], werte) if w != x]
                            st.error(f"Nicht ganz – falsch: {', '.join(l.rstrip(' =') for l in falsch)}")
            with st.expander("Lösungsweg anzeigen"):
                st.markdown(auf["loesung"])
    st.button("Nächste Aufgabe", on_click=neue_aufgabe, type="primary")


# =================================================================== MATERIAL
MATERIAL_DIR = Path(__file__).parent / "material"
MATERIAL = [
    ("Lernflyer", "Lernflyer.pdf",
     "Alle Formeln und Regeln für die Klassenarbeit auf 2 Seiten.", None),
    ("Aufgabenblätter 1–3", "Aufgabenblaetter.pdf",
     "Lineare Funktionen · Quadratische Funktionen · Potenzgesetze", "Loesungen.pdf"),
    ("Aufgabenblätter 4–7", "Aufgabenblaetter_2.pdf",
     "Lineare Funktionen · Scheitelpunkt & Nullstellen ablesen · pq-Formel · Potenzgesetze",
     "Loesungen_2.pdf"),
]


def seite_material():
    st.title("Material zum Ausdrucken")
    st.caption("Erst die Aufgaben selbst rechnen, dann mit den Lösungen vergleichen.")
    for titel, datei, beschreibung, loesung in MATERIAL:
        pfad = MATERIAL_DIR / datei
        if not pfad.exists():
            continue
        with st.container(border=True):
            st.subheader(titel)
            st.write(beschreibung)
            c1, c2 = st.columns(2)
            c1.download_button(titel, pfad.read_bytes(), file_name=datei, mime="application/pdf",
                               icon=":material/download:", type="primary", width="stretch",
                               on_click="ignore", key=f"dl_{datei}")
            if loesung and (MATERIAL_DIR / loesung).exists():
                c2.download_button("Lösungen", (MATERIAL_DIR / loesung).read_bytes(), file_name=loesung,
                                   mime="application/pdf", icon=":material/download:", width="stretch",
                                   on_click="ignore", key=f"dl_{loesung}")


# =================================================================== NAVIGATION
with st.sidebar:
    st.radio("Schwierigkeit", ["Leicht", "Schwer"], key="level", on_change=level_gewechselt,
             help="Leicht: sehr einfache Erklärungen und Aufgaben. Schwer: Klassenarbeits-Niveau.")
nav = st.navigation([
    st.Page(seite_lernen, title="Lernen", url_path="lernen", default=True),
    st.Page(seite_quiz, title="Quiz", url_path="quiz"),
    st.Page(seite_aufgaben, title="Aufgaben", url_path="aufgaben"),
    st.Page(seite_material, title="Material", url_path="material"),
])
nav.run()
