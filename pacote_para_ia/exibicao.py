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
    max-width: min(1080px, 100%);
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

/* Ícones (Material Symbols, fonte que já vem com o Streamlit: funciona offline) */
.stApp h1 [data-testid="stIconMaterial"], .stApp h2 [data-testid="stIconMaterial"],
.stApp h3 [data-testid="stIconMaterial"], [data-testid="stExpander"] summary [data-testid="stIconMaterial"] {{
    color: {COR_PRIMARIA};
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
/* Rótulos e valores longos quebram linha em vez de serem cortados com "..." */
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * {{
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    overflow-wrap: anywhere;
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

/* Menu do celular: botões no topo da página. No computador fica escondido
   (a navegação é a barra lateral); em telas estreitas a barra lateral some atrás de um ícone. */
[class*="st-key-nav_celular"] {{ display: none !important; }}

/* ---------- Celular (até 640px) ---------- */
@media (max-width: 640px) {{
    /* o cabeçalho fixo (botão da barra lateral) ficava por cima do texto ao rolar;
       no celular a navegação é o menu de botões, então ele sai */
    header[data-testid="stHeader"] {{ display: none; }}
    [data-testid="stMainBlockContainer"] {{
        padding: 1rem 0.75rem 2rem 0.75rem;
    }}
    [class*="st-key-card_"] {{ padding: 0.875rem 1rem; border-radius: 10px; }}
    [class*="st-key-veredito"] {{ padding: 0.625rem 0.75rem; }}
    .stApp h1 {{ font-size: 1.375rem; line-height: 1.25; }}
    .stApp h2, .stApp h3 {{ font-size: 1rem; }}
    [data-testid="stMetricValue"] {{ font-size: 1.2rem; }}
    [data-testid="stMetricLabel"] p {{ font-size: 0.75rem; }}

    [class*="st-key-nav_celular"] {{
        display: flex !important;
        gap: 0.375rem;
        margin-bottom: 0.25rem;
    }}
    [class*="st-key-nav_celular"] a {{
        justify-content: center;
        min-height: 2.75rem;                 /* alvo de toque confortável (44px) */
        padding: 0.25rem 0.5rem;
        background: #FFFFFF;
        border: 1px solid {COR_BORDA};
        border-radius: 999px;
    }}
    [class*="st-key-nav_celular"] a p {{ font-size: 0.8rem; white-space: nowrap; }}
}}
</style>
"""


def aplicar_estilo(pagina_atual=None):
    """Injeta o CSS do visual. Chamado uma vez por execução, no app.py.

    pagina_atual é o url_path da página aberta ("" na inicial): destaca o botão
    dela no menu do celular. O Streamlit não marca o link ativo com um atributo
    estável, então o botão é achado pelo href.
    """
    css = _CSS
    if pagina_atual is not None:
        css += f"""<style>
@media (max-width: 640px) {{
    [class*="st-key-nav_celular"] a[href="{pagina_atual}"] {{
        background: {COR_DESTAQUE}; border-color: {COR_PRIMARIA};
    }}
    [class*="st-key-nav_celular"] a[href="{pagina_atual}"] p,
    [class*="st-key-nav_celular"] a[href="{pagina_atual}"] [data-testid="stIconMaterial"] {{
        color: {COR_PRIMARIA}; font-weight: 600;
    }}
}}
</style>"""
    st.markdown(css, unsafe_allow_html=True)


def aviso_exemplo():
    if cfg.DADOS_DE_EXEMPLO:
        st.warning(
            "**Dados de exemplo.** Os números desta página são simulados só para "
            "mostrar o molde do site. Não use para decidir vendas.",
            icon=":material/construction:",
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


# Sem a barra de ferramentas do Plotly: ela cobre o gráfico e atrapalha o toque.
CONFIG_GRAFICO = {"displayModeBar": False, "scrollZoom": False, "responsive": True}


def celular():
    """True quando o navegador se identifica como celular (User-Agent). Só muda altura e margens."""
    try:
        ua = st.context.headers.get("User-Agent", "") or ""
    except Exception:
        return False
    return any(t in ua for t in ("Mobi", "Android", "iPhone"))


def layout_grafico(fig, altura, **extra):
    """Visual comum dos gráficos. No celular, gráficos altos ficam ~25% mais baixos."""
    mobile = celular()
    if mobile and altura > 200:
        altura = round(altura * 0.75)
    if "legend" in extra:  # legenda sempre embaixo, na horizontal
        extra["legend"] = {**dict(orientation="h", x=0, y=-0.22 if mobile else -0.15), **extra["legend"],
                           "orientation": "h"}
    fig.update_layout(height=altura, margin=dict(l=4 if mobile else 10, r=4 if mobile else 10, t=8, b=8),
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                      font=dict(family=FONTE, color=COR_TEXTO, size=11 if mobile else 12),
                      dragmode=False, separators=",.", **extra)
    # eixos travados: arrastar o dedo rola a página em vez de dar zoom no gráfico
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def mostrar_grafico(fig):
    st.plotly_chart(fig, width="stretch", config=CONFIG_GRAFICO)
