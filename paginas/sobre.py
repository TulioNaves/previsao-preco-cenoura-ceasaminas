"""Sobre: problema, fonte dos dados e limitações."""
import streamlit as st

import config as cfg
import dados
import exibicao as ex

hist = dados.historico()
resumo = dados.resumo()

st.title("Sobre")
ex.aviso_exemplo()

st.header("O problema")
st.markdown(f"""
Rio Paranaíba (MG) é uma região produtora de cenoura que vende para a CeasaMinas, e o preço
no atacado oscila muito: entre {hist['data'].min():%Y} e {hist['data'].max():%Y}, a média semanal
variou de **{ex.brl(hist['preco'].min())}** a **{ex.brl(hist['preco'].max())}/kg**.
Para o produtor, vender na semana certa ou na errada faz grande diferença na renda.

Este site mostra, para a {cfg.MERCADO}, a **faixa de preço esperada** para as próximas semanas,
um **alerta com a chance de queda forte** e um **placar** que compara a IA com uma regra simples,
para apoiar a decisão de quando vender.
""")

st.header("Fonte dos dados")
fonte = f"[{cfg.FONTE}]({cfg.LINK_FONTE})" if cfg.LINK_FONTE else cfg.FONTE
st.markdown(f"""
- **Origem:** {fonte}, dados oficiais de preços praticados nas Ceasas.
- **Mercado:** {cfg.MERCADO}.
- **Produto:** cenoura, preço em R$/kg.
- **Frequência usada no site:** média semanal.
- **Período:** {hist['data'].min():%d/%m/%Y} a {hist['data'].max():%d/%m/%Y} ({len(hist)} semanas).
""")

st.header("Como ler os resultados")
st.markdown("""
- **Faixa de preço:** intervalo de 80% calculado a partir do preço de hoje e das variações semanais reais do histórico. A página “Como sabemos que funciona” mostra quantas vezes ele acertou. Não é uma promessa de preço.
- **Alerta de queda:** a chance de o preço cair bastante em poucas semanas, calculada pela IA (regressão logística) e comparada com o limite do alerta.
- **Placar:** quantas vezes a IA acerta, lado a lado com uma regra simples. O site mostra o resultado como ele é.
- O site não treina nem calcula previsões: só lê os arquivos prontos da parte de IA e exibe.
""")

st.header("Limitações")
st.markdown("""
- **É preço de atacado, não o preço pago ao produtor.** O valor recebido na roça costuma ser
  menor, por causa de frete, comissões e classificação do produto.
- **Choques inesperados** (chuva forte, geada, greve, mudança no frete, oferta de outras
  regiões) podem mover o preço de um jeito que o histórico não mostra.
- **Média semanal esconde variações dentro da semana.**
- **Desempenho passado não garante desempenho futuro.** Por isso a página
  “Como sabemos que funciona” mostra o placar da IA contra uma regra simples.
- **Quanto mais longe a semana, maior a incerteza.**
- Os resultados são um **apoio à decisão**, não uma recomendação de venda.
""")

if cfg.DADOS_DE_EXEMPLO:
    st.info(
        "Esta versão é um molde com **dados simulados**. Os números serão trocados pelos "
        "resultados reais do modelo quando ele estiver pronto.",
        icon="🚧",
    )
