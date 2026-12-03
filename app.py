"""Ponto de entrada do site. Rode com:  streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Previsão do preço da cenoura", layout="wide")

paginas = [
    st.Page("paginas/produtor.py", title="Para o produtor", icon="🥕", default=True),
    st.Page("paginas/avaliacao.py", title="Como sabemos que funciona", icon="✅"),
    st.Page("paginas/sobre.py", title="Sobre", icon="ℹ️"),
]
st.navigation(paginas).run()
