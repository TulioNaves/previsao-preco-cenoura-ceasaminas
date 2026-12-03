"""LEITURA DOS DADOS — o único módulo que abre arquivos.

Lê os arquivos prontos da parte de IA (pasta app_dados/) e devolve tabelas com
nomes internos fixos (ver config.py). Não treina modelo nem calcula previsão:
só lê, filtra e converte formatos. Se um arquivo opcional faltar, a função
devolve None e a tela esconde a parte correspondente.

Funções usadas pelas páginas:
    historico()       -> DataFrame [data, preco]                       obrigatório
    faixa()           -> DataFrame [horizonte, base, inferior, superior, data_alvo] ou None
    alerta()          -> dict {queda, horizonte, chance, chance_normal, status, semana} ou None
    placar()          -> DataFrame [metodo, acerto, eh_ia, ganho_pp, ic_inf, ic_sup] ou None
    placar_detalhe()  -> DataFrame com todos os recortes do teste final ou None
    faixa_placar()    -> DataFrame com o acerto da faixa por horizonte ou None
    avaliacao()       -> DataFrame [data, real, ia, dentro_faixa] (1 semana) ou None
    resumo()          -> dict de textos (vazio se faltar)
    metodos_disponiveis(av) -> {nome_interno: rótulo}
"""
import json
import re

import pandas as pd
import streamlit as st

import config as cfg


def _ler_csv(nome_arquivo, colunas, opcionais=(), obrigatorio=False, datas=()):
    """Lê um CSV e renomeia as colunas para os nomes internos."""
    caminho = cfg.PASTA_DADOS / nome_arquivo
    if not caminho.exists():
        if obrigatorio:
            st.error(f"Arquivo obrigatório `{nome_arquivo}` não encontrado em `{cfg.PASTA_DADOS}`. "
                     "Confira a pasta (PASTA_DADOS_CENOURA) e os nomes em config.py.")
            st.stop()
        return None

    df = pd.read_csv(caminho, sep=cfg.CSV_SEPARADOR, decimal=cfg.CSV_DECIMAL)
    renomear, faltando = {}, []
    for interno, no_arquivo in colunas.items():
        if no_arquivo in df.columns:
            renomear[no_arquivo] = interno
        elif interno not in opcionais:
            faltando.append(no_arquivo)
    if faltando:
        msg = (f"`{nome_arquivo}`: coluna(s) {', '.join(faltando)} não encontrada(s). "
               f"Colunas no arquivo: {', '.join(df.columns)}. Ajuste config.py.")
        if obrigatorio:
            st.error(msg)
            st.stop()
        st.warning(msg + " Essa parte do site ficará escondida.")
        return None
    df = df.rename(columns=renomear)
    df = df[[c for c in colunas if c in renomear.values()]]
    for col in datas:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], format=cfg.FORMATO_DATA)
    return df


def _numero(texto):
    """Converte '69.1' ou '69,1%' em 69.1; devolve None se não der."""
    try:
        return float(str(texto).replace("%", "").replace(",", ".").strip())
    except ValueError:
        return None


def _parse_ia(texto):
    """'acur.bal 69.1% | AUC 0.76 | ...' -> 69.1 (acurácia balanceada, em %)."""
    m = re.search(r"acur\.bal\s*([\d.]+)%", str(texto))
    return float(m.group(1)) if m else None


def _parse_baseline(texto):
    """'nivel 69.8% (maioria 50.0, ...)' -> 69.8 (em %)."""
    m = re.match(r"\s*[A-Za-zçãéíóúâêô_ ]+?\s*([\d.]+)%", str(texto))
    return float(m.group(1)) if m else None


def _parse_ic(texto):
    """'[-11.0; 3.1]' -> (-11.0, 3.1)."""
    nums = re.findall(r"-?\d+(?:\.\d+)?", str(texto))
    return (float(nums[0]), float(nums[1])) if len(nums) >= 2 else (None, None)


@st.cache_data
def historico():
    df = _ler_csv(cfg.ARQ_SERIE, cfg.COLUNAS_SERIE, obrigatorio=True, datas=["data"])
    return df.dropna().sort_values("data").reset_index(drop=True)


@st.cache_data
def faixa():
    df = _ler_csv(cfg.ARQ_FAIXA, cfg.COLUNAS_FAIXA, datas=["semana_base"])
    if df is None or df.empty:
        return None
    df = df[df["horizonte"].isin(cfg.HORIZONTES_FAIXA)].sort_values("horizonte").reset_index(drop=True)
    if df.empty:
        return None
    # data-alvo = semana-base + horizonte em semanas (aritmética de calendário, não previsão)
    df["data_alvo"] = df["semana_base"] + pd.to_timedelta(df["horizonte"] * 7, unit="D")
    return df[["horizonte", "base", "inferior", "superior", "data_alvo"]]


@st.cache_data
def alerta():
    df = _ler_csv(cfg.ARQ_ALERTA_ATUAL, cfg.COLUNAS_ALERTA_ATUAL, datas=["semana"])
    if df is None or df.empty:
        return None
    df = df[df["produto"].astype(str).str.upper() == cfg.PRODUTO_PADRAO.upper()]
    if df.empty:
        return None
    linha = df.sort_values("semana").iloc[-1]
    return {
        "queda": cfg.ALERTA_QUEDA_LIMIAR_PCT / 100,
        "horizonte": cfg.ALERTA_QUEDA_JANELA_SEM,
        "chance": float(linha["chance"]),            # já vem como fração (0,225)
        "chance_normal": float(linha["chance_normal"]),  # limiar "normal" (0,207)
        "status": str(linha["status"]).strip().capitalize(),
        "semana": linha["semana"],
    }


@st.cache_data
def _placar_linhas():
    df = _ler_csv(cfg.ARQ_ALERTA_PLACAR, cfg.COLUNAS_ALERTA_PLACAR)
    if df is None or df.empty:
        return None
    df = df[(df["periodo"] == cfg.PERIODO_PLACAR) & (df["tarefa"] == cfg.TAREFA_PLACAR)].copy()
    return df if not df.empty else None


@st.cache_data
def placar():
    df = _placar_linhas()
    if df is None:
        return None
    linha = df[df["recorte"] == cfg.RECORTE_PLACAR]
    if linha.empty:
        return None
    l = linha.iloc[0]
    ia_pct = _parse_ia(l["ia"])
    base_pct = _parse_baseline(l["baseline"])
    ic_inf, ic_sup = _parse_ic(l["ic"])
    if ia_pct is None or base_pct is None:
        return None
    extra = {"ganho_pp": float(l["ganho_pp"]) if pd.notna(l["ganho_pp"]) else None,
             "ic_inf": ic_inf, "ic_sup": ic_sup}
    return pd.DataFrame([
        {"metodo": cfg.NOME_IA_PLACAR, "acerto": ia_pct / 100, "eh_ia": True, **extra},
        {"metodo": cfg.ROTULO_REGRA_SIMPLES, "acerto": base_pct / 100, "eh_ia": False, **extra},
    ])


@st.cache_data
def placar_detalhe():
    df = _placar_linhas()
    if df is None:
        return None
    linhas = []
    for _, l in df.iterrows():
        ic_inf, ic_sup = _parse_ic(l["ic"])
        linhas.append({
            "recorte": l["recorte"],
            "n": int(l["n"]) if pd.notna(l["n"]) else None,
            "ia_pct": _parse_ia(l["ia"]),
            "regra_pct": _parse_baseline(l["baseline"]),
            "ganho_pp": float(l["ganho_pp"]) if pd.notna(l["ganho_pp"]) else None,
            "ic_inf": ic_inf, "ic_sup": ic_sup,
        })
    return pd.DataFrame(linhas)


@st.cache_data
def faixa_placar():
    df = _ler_csv(cfg.ARQ_FAIXA_PLACAR, cfg.COLUNAS_FAIXA_PLACAR)
    if df is None or df.empty:
        return None
    return df.sort_values("horizonte").reset_index(drop=True)


@st.cache_data
def avaliacao():
    """Previsto x real da faixa, só para o horizonte de 1 semana."""
    df = _ler_csv(cfg.ARQ_ACERTOS, cfg.COLUNAS_ACERTOS, datas=["data"])
    if df is None or df.empty:
        return None
    df = df[df["horizonte"] == cfg.HORIZONTES_FAIXA[0]]
    if df.empty:
        return None
    return df.sort_values("data")[["data", "real", "ia", "dentro_faixa"]].reset_index(drop=True)


@st.cache_data
def resumo():
    caminho = cfg.PASTA_DADOS / cfg.ARQ_RESUMO
    if not caminho.exists():
        return {}
    bruto = json.loads(caminho.read_text(encoding="utf-8"))
    saida = {interno: bruto.get(chave) for interno, chave in cfg.CHAVES_RESUMO.items()}
    return {k: v for k, v in saida.items() if v not in (None, "")}


def metodos_disponiveis(av):
    """Séries do gráfico previsto x real."""
    return {"ia": "Previsão do modelo (Random Forest)"} if "ia" in av.columns else {}
