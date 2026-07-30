import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from tab_parser import parse_tab, bouw_frequentiematrix
from visualiser import teken_gitaarhals, teken_pentatoniek
from key_detector import detecteer_key
from pentatonic import bereken_schaalposities, NOTEN, SCHAAL_INTERVALLEN

import streamlit as st

st.title("Gitaar Tab Visualizer")

# st.tabs() geeft een lijst van 'container'-objecten terug, één per tabblad.
# De with-blokken hieronder zorgen dat elke widget in het juiste tabblad terechtkomt.
tab_heatmap, tab_penta = st.tabs(["Tab Heatmap", "Pentatonische schalen"])

# ── Tabblad 1: Tab Heatmap ────────────────────────────────────────────────────
with tab_heatmap:
    if "tab_tekst" not in st.session_state:
        st.session_state.tab_tekst = ""

    def wis_tekst():
        st.session_state.tab_tekst = ""

    tekst = st.text_area("Voer hier je gitaar tab in (gebruik de standaard indeling met snaarletters en fretnummers):",
                         height=200, key="tab_tekst")

    col1, col2 = st.columns([1, 1])
    with col1:
        visualiseer = st.button("Visualiseer")
    with col2:
        st.button("Wis", on_click=wis_tekst)

    if visualiseer:
        noten = parse_tab(tekst)
        matrix = bouw_frequentiematrix(noten)
        fig = teken_gitaarhals(matrix)
        st.pyplot(fig)

        top3 = detecteer_key(matrix)
        if top3:
            st.subheader("Waarschijnlijke key")
            for rang, (score, key) in enumerate(top3):
                if rang == 0:
                    st.write(f"**1. {key}** — correlatie: {score}")
                else:
                    st.write(f"{rang + 1}. {key} — correlatie: {score}")

# ── Tabblad 2: Pentatonische schalen ─────────────────────────────────────────
with tab_penta:
    st.write("Kies een rootnoot en schaaltype om te zien waar alle schaalposities op de hals zitten.")
    st.write("🔴 Rode cirkels = rootnoot &nbsp;&nbsp; 🔵 Blauwe cirkels = overige schaalwoten")

    # st.columns() verdeelt de breedte in twee gelijke kolommen naast elkaar
    col_noot, col_type = st.columns(2)
    with col_noot:
        # selectbox toont een dropdown; de eerste optie is de standaardkeuze
        rootnoot = st.selectbox("Rootnoot", NOTEN, index=NOTEN.index('A'))
    with col_type:
        schaaltype = st.selectbox("Schaaltype", list(SCHAAL_INTERVALLEN.keys()))

    max_fret = st.slider("Toon frets 0 t/m", min_value=5, max_value=24, value=12)

    posities = bereken_schaalposities(rootnoot, schaaltype, max_fret=max_fret)
    fig_penta = teken_pentatoniek(posities, rootnoot, schaaltype, max_fret=max_fret)
    st.pyplot(fig_penta)

    # Toon de noten van de schaal als tekst ter referentie
    # Een set behoud geen volgorde; sorted() sorteert op alfabet
    unieke_noten = sorted({nootnaam for _, _, _, nootnaam in posities})
    st.caption(f"Noten in {rootnoot} {schaaltype}: {', '.join(unieke_noten)}")

