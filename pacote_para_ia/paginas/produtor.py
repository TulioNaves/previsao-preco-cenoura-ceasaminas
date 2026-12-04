"""Tela do produtor: faixa de preço, alerta de queda e placar da IA."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import config as cfg
import dados
import exibicao as ex

hist = dados.historico()
faixa = dados.faixa()
alerta = dados.alerta()
placar = dados.placar()
resumo = dados.resumo()

atual = hist.iloc[-1]

st.title("Preço da cenoura na CeasaMinas")
st.caption(f"Preço médio semanal no atacado, em R$/kg · {cfg.MERCADO}")
ex.aviso_exemplo()

with st.container(border=True, key="card_preco"):
    st.metric(f"Preço atual (semana de {atual['data']:%d/%m/%Y})", f"{ex.brl(atual['preco'])}/kg")

# ----------------------------------------------------------------------------
# Cartão 1: faixa de preço
# ----------------------------------------------------------------------------
with st.container(border=True, key="card_faixa"):
    st.subheader(":material/show_chart: Faixa de preço esperada")
    if faixa is None:
        st.info("A faixa de preço ainda não foi entregue pela IA.", icon=":material/hourglass_empty:")
    else:
        base = faixa["base"].iloc[0]
        st.caption(f"Base de {ex.brl(base)}/kg (semana de {atual['data']:%d/%m/%Y}) · "
                   f"{ex.pct(cfg.NIVEL_FAIXA, 0)} de chance de o preço ficar dentro da faixa.")
        cols = st.columns(len(faixa))
        for col, (_, f) in zip(cols, faixa.iterrows()):
            col.metric(f"Em {ex.semanas(f['horizonte'])} ({f['data_alvo']:%d/%m})",
                       f"{ex.brl(f['inferior'])} a {ex.brl(f['superior'])}")

        recente = hist.tail(26)
        ponte = pd.DataFrame({"data": [atual["data"]], "inferior": [atual["preco"]],
                              "superior": [atual["preco"]]})
        f2 = pd.concat([ponte, faixa.rename(columns={"data_alvo": "data"})[["data", "inferior", "superior"]]],
                       ignore_index=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=pd.concat([f2["data"], f2["data"][::-1]]),
            y=pd.concat([f2["superior"], f2["inferior"][::-1]]),
            mode="lines", fill="toself", fillcolor=ex.COR_FAIXA, line=dict(width=0),
            name="Faixa esperada", hoverinfo="skip"))
        fig.add_trace(go.Scatter(
            x=recente["data"], y=recente["preco"], mode="lines", name="Preço observado",
            line=dict(color=ex.COR_REAL, width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>R$ %{y:.2f}/kg<extra></extra>"))
        fig.add_vline(x=atual["data"], line=dict(color=ex.COR_REGRA, width=1, dash="dot"))
        ex.layout_grafico(fig, 320, hovermode="x unified", yaxis_title="R$/kg",
                          legend=dict(orientation="h"))
        fig.update_yaxes(gridcolor=ex.COR_GRADE, rangemode="tozero")
        fig.update_xaxes(showgrid=False, tickformat="%m/%Y")
        ex.mostrar_grafico(fig)
        with st.expander("Como a faixa é calculada", icon=":material/calculate:"):
            st.markdown("A faixa é **estatística**, não uma previsão da IA: parte do preço de hoje e "
                        "aplica as variações semanais reais do histórico. A página "
                        "“Como sabemos que funciona” mostra quantas vezes ela acertou.")
        if resumo.get("texto_faixa"):
            st.caption(resumo["texto_faixa"])

# ----------------------------------------------------------------------------
# Cartão 2: alerta de queda
# ----------------------------------------------------------------------------
with st.container(border=True, key="card_alerta"):
    st.subheader(":material/trending_down: Alerta de queda")
    if alerta is None:
        st.info("O alerta de queda ainda não foi entregue pela IA.", icon=":material/hourglass_empty:")
    else:
        st.caption(f"Chance de queda de {ex.pct(alerta['queda'], 0)} ou mais nas próximas "
                   f"{ex.semanas(alerta['horizonte'])}.")
        c1, c2 = st.columns(2)
        c1.metric("Chance hoje", ex.pct(alerta["chance"]))
        c2.metric("Limite do alerta (média de todas as Ceasas e produtos)", ex.pct(alerta["chance_normal"]))
        dif = alerta["chance"] - alerta["chance_normal"]
        sentido = "acima" if dif > 0 else "abaixo" if dif < 0 else "igual"
        st.markdown(f"**{alerta['status']}.** Hoje a chance está **{sentido} do limite**"
                    + ("" if dif == 0 else f" ({ex.pp(dif)})") + ".")
        fig = go.Figure(go.Bar(
            x=[alerta["chance"] * 100, alerta["chance_normal"] * 100], y=["Hoje", "Limite"],
            orientation="h", marker_color=[ex.COR_ALERTA, ex.COR_REGRA],
            text=[ex.pct(alerta["chance"]), ex.pct(alerta["chance_normal"])], textposition="outside",
            cliponaxis=False, hoverinfo="skip"))
        ex.layout_grafico(fig, 120, yaxis=dict(autorange="reversed"), xaxis_title="%")
        fig.update_layout(margin=dict(r=60))
        fig.update_xaxes(gridcolor=ex.COR_GRADE, rangemode="tozero")
        ex.mostrar_grafico(fig)
        # o limite (limiar_decisao) é a taxa de quedas no treino, juntando todas as Ceasas e produtos
        with st.expander("Como o limite é definido", icon=":material/rule:"):
            st.markdown(f"O alerta dispara acima de {ex.pct(alerta['chance_normal'])}: a frequência de "
                        f"quedas de {ex.pct(alerta['queda'], 0)} ou mais em "
                        f"{ex.semanas(alerta['horizonte'])} no histórico, média de todas as Ceasas e produtos.")
        if resumo.get("texto_alerta"):
            st.caption(resumo["texto_alerta"])

# ----------------------------------------------------------------------------
# Cartão 3: placar honesto
# ----------------------------------------------------------------------------
with st.container(border=True, key="card_placar"):
    st.subheader(":material/balance: Placar: IA x regra simples")
    if placar is None:
        st.info("O placar ainda não foi entregue pela IA.", icon=":material/hourglass_empty:")
    else:
        st.caption("Acurácia balanceada no teste final, com semanas que a IA não viu.")
        cols = st.columns(len(placar))
        for col, (_, linha) in zip(cols, placar.iterrows()):
            col.metric(linha["metodo"], ex.pct(linha["acerto"]))
        l = placar.iloc[0]
        ic_inf, ic_sup = l["ic_inf"], l["ic_sup"]
        dif = l["ganho_pp"]
        if ic_inf is not None and ic_sup is not None and ic_inf <= 0 <= ic_sup:
            veredito = "**Empate.** O intervalo inclui zero, então a diferença pode não existir."
        elif dif > 0:
            veredito = "**A IA ficou à frente**, com diferença que se sustenta no intervalo."
        else:
            veredito = "**A regra simples ficou à frente**, com diferença que se sustenta no intervalo."
        with st.container(key="veredito"):
            st.markdown(f"Diferença da IA: **{ex.num_sinal(dif)} p.p.** "
                        f"(intervalo de 95%: {ex.num_sinal(ic_inf)} a "
                        f"{ex.num_sinal(ic_sup)} p.p.). {veredito}")
        if resumo.get("texto_placar"):
            st.caption(resumo["texto_placar"])

st.caption(cfg.AVISO_FINAL)
