import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from tab_parser import parse_tab, bouw_frequentiematrix
from visualiser import teken_gitaarhals
from key_detector import detecteer_key  # importeer de functie die de key detecteert

import streamlit as st

st.title("Gitaar Tab Heatmap")

# session_state is Streamlit's geheugen dat bewaard blijft tussen knopaanslagen
# We gebruiken het om de inhoud van het tekstveld te kunnen wissen
if "tab_tekst" not in st.session_state:
    st.session_state.tab_tekst = ""

# on_click wordt aangeroepen vóórdat Streamlit het script herstart,
# zodat het tekstveld de lege waarde ziet bij het hertekenen
def wis_tekst():
    st.session_state.tab_tekst = ""

# key="tab_tekst" koppelt het tekstveld aan session_state zodat Wis werkt
tekst = st.text_area("Voer hier je gitaar tab in (gebruik de standaard indeling met snaarletters en fretnummers):",
                     height=200, key="tab_tekst")

# Twee kolommen naast elkaar voor de knoppen onder het tekstveld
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

    # detecteer_key geeft een lijst van 3 tuples terug: [(score, key), (score, key), (score, key)]
    # Een tuple is een paar waarden die bij elkaar horen, hier: (getal, tekst)
    top3 = detecteer_key(matrix)

    if top3:
        st.subheader("Waarschijnlijke key")
        # enumerate geeft bij elke stap een rangnummer (0, 1, 2) mee
        for rang, (score, key) in enumerate(top3):
            if rang == 0:
                # Beste kandidaat vetgedrukt weergeven
                st.write(f"**1. {key}** — correlatie: {score}")
            else:
                st.write(f"{rang + 1}. {key} — correlatie: {score}")
