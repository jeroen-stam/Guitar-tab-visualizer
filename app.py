import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from tab_parser import parse_tab, bouw_frequentiematrix
from visualiser import teken_gitaarhals
from key_detector import detecteer_key

import streamlit as st

st.title("Gitaar Tab Heatmap")
tekst = st.text_area("Voer hier je gitaar tab in (gebruik de standaard indeling met snaarletters en fretnummers):", height=200)
if st.button("Visualiseer"):
    noten = parse_tab(tekst)
    matrix = bouw_frequentiematrix(noten)
    fig = teken_gitaarhals(matrix)
    st.pyplot(fig)

    key, score = detecteer_key(matrix)
    st.write(f"Gedetecteerde key: {key} ({score} noten matchen)")
