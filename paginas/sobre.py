"""Sobre: problema, fonte dos dados e limitações."""
import streamlit as st

import config as cfg
import dados
import exibicao as ex

hist = dados.historico()
resumo = dados.resumo()

st.title("Sobre")
st.caption("O problema, a fonte dos dados e os limites do site.")
ex.aviso_exemplo()

with st.container(border=True, key="card_problema"):
    st.subheader(":material/agriculture: O problema")
    st.markdown(f"""
Rio Paranaíba (MG) produz cenoura e vende para a CeasaMinas. Entre {hist['data'].min():%Y} e
{hist['data'].max():%Y}, a média semanal no atacado variou de **{ex.brl(hist['preco'].min())}** a
**{ex.brl(hist['preco'].max())}/kg**, e vender na semana certa faz diferença na renda.

O site mostra a **faixa de preço esperada**, um **alerta de queda forte** e um **placar** da IA
contra uma regra simples, para apoiar a decisão de quando vender.
""")

with st.container(border=True, key="card_fonte"):
    st.subheader(":material/database: Fonte dos dados")
    fonte = f"[{cfg.FONTE}]({cfg.LINK_FONTE})" if cfg.LINK_FONTE else cfg.FONTE
    st.markdown(f"""
- **Origem:** {fonte}, preços oficiais praticados nas Ceasas.
- **Mercado:** {cfg.MERCADO} · cenoura, R$/kg, média semanal.
- **Período:** {hist['data'].min():%d/%m/%Y} a {hist['data'].max():%d/%m/%Y} ({len(hist)} semanas).
""")

with st.container(border=True, key="card_leitura"):
    st.subheader(":material/menu_book: Como ler os resultados")
    st.markdown("""
- **Faixa de preço:** intervalo de 80% calculado a partir do preço de hoje e das variações semanais reais do histórico. Não é promessa de preço.
- **Alerta de queda:** chance de o preço cair bastante em poucas semanas, calculada pela IA (regressão logística) e comparada com o limite do alerta.
- **Placar:** acertos da IA lado a lado com uma regra simples, mostrados como são.
""")
    with st.expander("O que o site faz e não faz", icon=":material/help:"):
        st.markdown("O site não treina nem calcula previsões: só lê os arquivos prontos da parte de IA e "
                    "exibe. A página “Como sabemos que funciona” mostra quantas vezes a faixa acertou.")

with st.container(border=True, key="card_limites"):
    st.subheader(":material/warning: Limitações e uso responsável")
    st.markdown("""
- **É preço de atacado, não o preço pago ao produtor.** Frete, comissões e classificação reduzem o valor recebido na roça.
- **Choques inesperados** (chuva forte, geada, greve, frete, oferta de outras regiões) podem mover o preço de um jeito que o histórico não mostra.
- **Média semanal esconde variações dentro da semana.**
- **Desempenho passado não garante desempenho futuro.** Por isso o site mostra o placar da IA contra uma regra simples.
- **Quanto mais longe a semana, maior a incerteza.**
- Os resultados são um **apoio à decisão**, não uma recomendação de venda.
""")

if cfg.DADOS_DE_EXEMPLO:
    st.info(
        "Esta versão é um molde com **dados simulados**. Os números serão trocados pelos "
        "resultados reais do modelo quando ele estiver pronto.",
        icon=":material/construction:",
    )
