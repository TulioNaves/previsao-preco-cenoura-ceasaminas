"""Aparência e formatação compartilhadas pelas páginas (cores, R$, %).

Não lê arquivos (isso é do dados.py) e não tem nomes de colunas dos arquivos
(isso é do config.py). Não calcula previsão nenhuma.
"""
import streamlit as st

import config as cfg

COR_IA = "#1f6feb"
COR_REAL = "#24292f"
COR_REGRA = "#8c959f"
COR_FAIXA = "rgba(31,111,235,0.15)"
COR_ALERTA = "#bf8700"


def aviso_exemplo():
    if cfg.DADOS_DE_EXEMPLO:
        st.warning(
            "**Dados de exemplo.** Os números desta página são simulados só para "
            "mostrar o molde do site. Não use para decidir vendas.",
            icon="ℹ️",
        )


def brl(valor):
    txt = f"R$ {abs(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"-{txt}" if valor < 0 else txt


def pct(fracao, casas=1, sinal=False):
    txt = f"{fracao * 100:+.{casas}f}%" if sinal else f"{fracao * 100:.{casas}f}%"
    return txt.replace(".", ",")


def pp(fracao):
    """Diferença em pontos percentuais, com sinal (ex.: +1,8 p.p.)."""
    numero = f"{fracao * 100:+.1f}".replace(".", ",")
    return f"{numero} p.p."


def semanas(n):
    n = int(n)
    return f"{n} semana" if n == 1 else f"{n} semanas"


def layout_grafico(fig, altura, **extra):
    fig.update_layout(height=altura, margin=dict(l=10, r=10, t=10, b=10), plot_bgcolor="white",
                      separators=",.", **extra)
    return fig
