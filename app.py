"""Ponto de entrada do site. Rode com:  streamlit run app.py"""
from pathlib import Path

import streamlit as st

import exibicao as ex

# Ícone da aba: arquivo local (assets/icone.png). Nenhum ícone Material é usado,
# porque o Streamlit busca na internet o desenho dos ícones Material usados na aba.
ICONE = str(Path(__file__).parent / "assets" / "icone.png")
st.set_page_config(page_title="Previsão do preço da cenoura", page_icon=ICONE, layout="wide")

paginas = [
    st.Page("paginas/produtor.py", title="Para o produtor", default=True),
    st.Page("paginas/avaliacao.py", title="Como sabemos que funciona"),
    st.Page("paginas/sobre.py", title="Sobre"),
]
pagina = st.navigation(paginas)
ex.aplicar_estilo(pagina_atual=pagina.url_path)

# Menu do celular: três botões no topo de cada página. O CSS (exibicao.py) só o mostra
# em telas de até 640px, onde a barra lateral fica escondida atrás de um ícone.
ROTULO_CURTO = {"Para o produtor": "Produtor", "Como sabemos que funciona": "Resultados", "Sobre": "Sobre"}
with st.container(horizontal=True, key="nav_celular"):
    for p in paginas:
        st.page_link(p, label=ROTULO_CURTO[p.title])

pagina.run()
