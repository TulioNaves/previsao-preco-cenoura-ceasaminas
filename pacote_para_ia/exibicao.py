"""Aparência e formatação compartilhadas pelas páginas (cores, CSS, R$, %).

Não lê arquivos (isso é do dados.py) e não tem nomes de colunas dos arquivos
(isso é do config.py). Não calcula previsão nenhuma.
"""
import streamlit as st

import config as cfg

# Paleta: slate + verdes do pôster. Se mudar COR_PRIMARIA, repita o valor em
# primaryColor (e COR_DESTAQUE em secondaryBackgroundColor), no .streamlit/config.toml.
COR_PRIMARIA = "#1E5631"     # verde-escuro do pôster
COR_SECUNDARIA = "#2E7D4F"   # tom secundário do pôster
COR_DESTAQUE = "#EEF5F0"     # fundo de destaque do pôster
COR_TEXTO = "#0F172A"
COR_TEXTO_SUAVE = "#64748B"
COR_BORDA = "#E2E8F0"
COR_FUNDO = "#F8FAFC"

COR_IA = COR_PRIMARIA
COR_REAL = COR_TEXTO
COR_REGRA = "#94A3B8"
COR_FAIXA = "rgba(30,86,49,0.14)"   # COR_PRIMARIA com transparência
COR_ALERTA = "#B45309"
COR_GRADE = COR_BORDA

FONTE = "system-ui, sans-serif"

# CSS só com fontes do sistema: sem @import, sem Google Fonts, sem CDN.
# Os cartões usam st.container(border=True, key="card_...") e são achados pela
# classe st-key-card_... que o Streamlit gera a partir da key.
_CSS = f"""
<style>
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2, .stApp h3,
.stApp [data-testid="stMetricValue"], .stApp [data-testid="stMarkdownContainer"] {{
    font-family: {FONTE};
}}
.stApp {{ color: {COR_TEXTO}; }}
.stApp a {{ color: {COR_SECUNDARIA}; }}
[data-testid="stMainBlockContainer"] {{
    max-width: 1080px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}}
header[data-testid="stHeader"] {{ background: transparent; }}

/* Tipografia */
.stApp h1 {{
    font-size: 1.75rem; font-weight: 600; letter-spacing: -0.02em;
    padding-bottom: 0.1rem;
}}
.stApp h2, .stApp h3 {{
    font-size: 1.05rem; font-weight: 600; letter-spacing: -0.01em;
    padding-top: 0.25rem; padding-bottom: 0.25rem;
}}
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] p {{
    color: {COR_TEXTO_SUAVE};
}}

/* Cartões */
[class*="st-key-card_"] {{
    background: #FFFFFF;
    border: 1px solid {COR_BORDA} !important;
    border-radius: 12px;
    padding: 1.25rem 1.5rem;
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
}}

/* KPIs */
[data-testid="stMetric"] {{ padding: 0.25rem 0; }}
[data-testid="stMetricLabel"] p {{
    font-size: 0.8rem; font-weight: 500; color: {COR_TEXTO_SUAVE};
}}
[data-testid="stMetricValue"] {{
    font-size: 1.5rem; font-weight: 600; letter-spacing: -0.01em;
    font-variant-numeric: tabular-nums;
}}

/* Expanders e tabelas */
[data-testid="stExpander"] details {{
    border: 1px solid {COR_BORDA}; border-radius: 8px; background: #FFFFFF;
}}
[data-testid="stExpander"] summary p {{ font-size: 0.875rem; color: {COR_TEXTO_SUAVE}; }}
[data-testid="stExpander"] summary:hover {{ background: {COR_DESTAQUE}; }}

/* Veredito do placar (fundo de destaque) */
[class*="st-key-veredito"] {{
    background: {COR_DESTAQUE};
    border-radius: 8px;
    padding: 0.75rem 1rem;
}}

/* Menu lateral */
[data-testid="stSidebar"] {{
    background: #FFFFFF; border-right: 1px solid {COR_BORDA};
}}
</style>
"""


def aplicar_estilo():
    """Injeta o CSS do visual. Chamado uma vez por execução, no app.py."""
    st.markdown(_CSS, unsafe_allow_html=True)


def aviso_exemplo():
    if cfg.DADOS_DE_EXEMPLO:
        st.warning(
            "**Dados de exemplo.** Os números desta página são simulados só para "
            "mostrar o molde do site. Não use para decidir vendas."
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


def num_sinal(valor, casas=1):
    """Número com sinal explícito e vírgula (ex.: −11,0 e +3,1). Usa o sinal de menos tipográfico."""
    if valor is None or valor != valor:
        return "—"
    return f"{valor:+.{casas}f}".replace("-", "−").replace(".", ",")


def semanas(n):
    n = int(n)
    return f"{n} semana" if n == 1 else f"{n} semanas"


def layout_grafico(fig, altura, **extra):
    fig.update_layout(height=altura, margin=dict(l=10, r=10, t=10, b=10),
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                      font=dict(family=FONTE, color=COR_TEXTO, size=12),
                      separators=",.", **extra)
    return fig
