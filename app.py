"""Ponto de entrada do site. Rode com:  streamlit run app.py"""
import streamlit as st

import exibicao as ex

st.set_page_config(page_title="Previsão do preço da cenoura", layout="wide")
ex.aplicar_estilo()

paginas = [
    st.Page("paginas/produtor.py", title="Para o produtor", default=True),
    st.Page("paginas/avaliacao.py", title="Como sabemos que funciona"),
    st.Page("paginas/sobre.py", title="Sobre"),
]
st.navigation(paginas).run()
