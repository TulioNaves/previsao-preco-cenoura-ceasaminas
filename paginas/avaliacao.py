"""Como sabemos que funciona: placar completo, faixa e previsto x real."""
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import config as cfg
import dados
import exibicao as ex


def num(v, casas=1):
    return "—" if v is None or v != v else f"{v:.{casas}f}".replace(".", ",")


st.title("Como sabemos que funciona")
st.caption("Resultados do teste da IA em semanas que ela não viu.")
ex.aviso_exemplo()

placar = dados.placar()
detalhe = dados.placar_detalhe()
faixa_p = dados.faixa_placar()
av = dados.avaliacao()
resumo = dados.resumo()

if placar is None and faixa_p is None and av is None:
    st.info("Os resultados do teste da IA ainda não foram entregues.", icon=":material/hourglass_empty:")
    st.stop()

# --- Placar do alerta de queda ---
if placar is not None or detalhe is not None:
    with st.container(border=True, key="card_placar_alerta"):
        st.subheader(":material/balance: Alerta de queda: IA x regra simples")
        if placar is not None:
            st.caption(f"Teste final, recorte {cfg.RECORTE_PLACAR.replace('_', ' ')} · "
                       "acurácia balanceada · barra maior é melhor.")
            ordem = placar.sort_values("acerto", ascending=False)
            fig = go.Figure(go.Bar(
                x=ordem["acerto"] * 100, y=ordem["metodo"], orientation="h",
                marker_color=[ex.COR_IA if ia else ex.COR_REGRA for ia in ordem["eh_ia"]],
                text=[ex.pct(v) for v in ordem["acerto"]], textposition="outside", cliponaxis=False,
                hovertemplate="%{y}: %{x:.1f}%<extra></extra>"))
            ex.layout_grafico(fig, 110, xaxis_title="%", yaxis=dict(autorange="reversed"))
            fig.update_layout(margin=dict(r=70))
            fig.update_xaxes(gridcolor=ex.COR_GRADE, range=[0, 100])
            ex.mostrar_grafico(fig)

        if detalhe is not None:
            st.markdown("Todos os recortes do teste final:")
            tab = detalhe.copy()
            tab["Diferença (p.p.)"] = tab["ganho_pp"].map(ex.num_sinal)
            tab["Intervalo 95% (p.p.)"] = [f"{ex.num_sinal(a)} a {ex.num_sinal(b)}"
                                           for a, b in zip(tab["ic_inf"], tab["ic_sup"])]
            tab["IA (%)"] = tab["ia_pct"].map(num)
            tab["Regra simples (%)"] = tab["regra_pct"].map(num)
            tab["Semanas/casos"] = tab["n"]
            st.dataframe(tab[["recorte", "Semanas/casos", "IA (%)", "Regra simples (%)",
                              "Diferença (p.p.)", "Intervalo 95% (p.p.)"]].rename(columns={"recorte": "Recorte"}),
                         hide_index=True, width="stretch")
            st.caption("Um recorte só mostra diferença real se o intervalo não incluir zero.")

# --- Faixa de preço ---
if faixa_p is not None:
    with st.container(border=True, key="card_faixa_placar"):
        st.subheader(":material/show_chart: A faixa de preço acertou?")
        tab = faixa_p.copy()
        tab_show = pd.DataFrame({
            "Horizonte": tab["horizonte"].map(lambda h: ex.semanas(h)),
            "Semanas testadas": tab["n_semanas"],
            "Preço real dentro da faixa (%)": tab["dentro_faixa"].map(num),
            "Largura da faixa (%)": tab["largura"].map(num),
            "Erro: preço de hoje (%)": tab["mape_hoje"].map(num),
            f"Erro: {tab['melhor_ia'].iloc[0]} (%)": tab["mape_ia"].map(num),
        })
        st.dataframe(tab_show, hide_index=True, width="stretch")
        if (tab["mape_hoje"] <= tab["mape_ia"]).all():
            st.markdown("Em erro médio, **nenhum modelo superou o preço de hoje** em nenhum horizonte. "
                        "Por isso o site mostra uma faixa estatística, e não um preço exato.")
        if resumo.get("texto_placar"):
            st.caption(resumo["texto_placar"])

# --- Previsto x real (1 semana) ---
if av is not None:
    with st.container(border=True, key="card_previsto_real"):
        metodos = dados.metodos_disponiveis(av)
        st.subheader(":material/timeline: Previsto x real, semana a semana (1 semana à frente)")
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=av["data"], y=av["real"], name="Preço real",
                                  line=dict(color=ex.COR_REAL, width=2)))
        for k, rotulo in metodos.items():
            fig2.add_trace(go.Scatter(x=av["data"], y=av[k], name=rotulo,
                                      line=dict(color=ex.COR_SECUNDARIA, width=1.75)))
        ex.layout_grafico(fig2, 360, hovermode="x unified", yaxis_title="R$/kg",
                          legend=dict(orientation="h"))
        fig2.update_yaxes(gridcolor=ex.COR_GRADE, tickprefix="R$ ", tickformat=".2f")
        fig2.update_xaxes(showgrid=False, tickformat="%m/%Y")
        ex.mostrar_grafico(fig2)
        st.caption(f"Dentro da faixa em {num((av['dentro_faixa'].mean()) * 100)}% das semanas do teste.")
