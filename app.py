"""Mathe-Lernapp: Lernen · Quiz · Aufgaben  —  Start: streamlit run app.py"""
import random
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st

from lernen import seite_lernen
from mathe import AUFGABEN, AUFGABEN_LEICHT, THEMEN, parse, pruefe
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
    c1, c2, c3 = st.columns([3, 1, 1])
    themen = c1.multiselect("Themen", THEMEN, default=THEMEN)
    anzahl = c2.number_input("Fragen", 5, 30, 10)
    c3.write("")
    if c3.button("Neues Quiz", width="stretch") or "quiz" not in st.session_state:
        neues_quiz(themen or THEMEN, anzahl)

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


def eingabefeld(feld, key):
    """Zahlenfeld oder Auswahl -> eingegebener Wert (None, wenn leer oder keine Zahl)"""
    if len(feld) == 3:
        return st.radio(feld[0], feld[2], index=None, key=key, horizontal=len(feld[2]) == 2)
    return parse(st.text_input(feld[0], key=key, placeholder="z. B. -3 oder 1/2"))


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
                werte = [eingabefeld(feld, f"in_{aid}_{i}") for i, feld in enumerate(auf["felder"])]
                pruefen = st.form_submit_button("Prüfen ", type="primary")
            if pruefen:
                if None in werte:
                    st.warning("Bitte alle Felder ausfüllen. Zahlen z. B. so: -3, 0,5 oder 1/2.")
                else:
                    falsch = pruefe(auf, werte)
                    if not st.session_state.geprueft:
                        st.session_state.punkte[1] += 1
                        st.session_state.punkte[0] += int(not falsch)
                        st.session_state.geprueft = True
                    if falsch:
                        st.error(f"Nicht ganz. Schau nochmal auf: {', '.join(falsch)}")
                    else:
                        st.success("Richtig! Weiter so.")
            with st.expander("Lösungsweg anzeigen"):
                st.markdown(auf["loesung"])
    st.button("Nächste Aufgabe", on_click=neue_aufgabe, type="primary")


# =================================================================== MATERIAL
MATERIAL_DIR = Path(__file__).parent / "material"
# Stufe -> [(Titel, PDF, Beschreibung, Lösungs-PDF oder None)]
MATERIAL = {
    "Leicht": [
        ("Lernblätter (leicht)", "Lernblaetter_leicht.pdf",
         "5 Seiten, eine pro Thema: Schritt für Schritt erklärt, mit Kurz-Check.", None),
        ("Arbeitsblätter (leicht)", "Arbeitsblaetter_leicht.pdf",
         "5 Blätter mit Tabellen und Lücken zum Ausfüllen.", "Arbeitsblaetter_leicht_Loesungen.pdf"),
    ],
    "Schwer": [
        ("Lernblätter (schwer)", "Lernblaetter.pdf",
         "3 Seiten: alle Regeln und Beispiele für die Klassenarbeit.", None),
        ("Arbeitsblätter (schwer)", "Arbeitsblaetter.pdf",
         "5 Blätter auf Klassenarbeits-Niveau.", "Arbeitsblaetter_Loesungen.pdf"),
    ],
}


def download(spalte, text, datei, **kwargs):
    spalte.download_button(text, (MATERIAL_DIR / datei).read_bytes(), file_name=datei, mime="application/pdf",
                           icon=":material/download:", width="stretch", on_click="ignore", key=f"dl_{datei}", **kwargs)


def seite_material():
    st.title("Material zum Ausdrucken")
    st.caption("Themen: " + " · ".join(THEMEN) + ". Erst selbst rechnen, dann mit den Lösungen vergleichen.")
    for stufe, eintraege in MATERIAL.items():
        st.subheader(stufe)
        for titel, datei, beschreibung, loesung in eintraege:
            with st.container(border=True):
                st.markdown(f"**{titel}**  \n{beschreibung}")
                c1, c2 = st.columns(2)
                download(c1, titel, datei, type="primary")
                if loesung:
                    download(c2, "Lösungen", loesung)


# =================================================================== NAVIGATION
with st.sidebar:
    st.radio("Schwierigkeit", ["Leicht", "Schwer"], key="level", on_change=level_gewechselt,
             help="Leicht: sehr einfache Erklärungen und Aufgaben. Schwer: Klassenarbeits-Niveau.")


def lernen():
    seite_lernen(leicht())


nav = st.navigation([
    st.Page(lernen, title="Lernen", url_path="lernen", default=True),
    st.Page(seite_quiz, title="Quiz", url_path="quiz"),
    st.Page(seite_aufgaben, title="Aufgaben", url_path="aufgaben"),
    st.Page(seite_material, title="Material", url_path="material"),
])
nav.run()
