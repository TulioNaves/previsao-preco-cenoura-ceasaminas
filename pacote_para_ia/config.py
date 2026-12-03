"""CONFIGURAÇÃO — o único lugar com nomes de arquivos, colunas e regras de exibição.

Os dados reais vêm da pasta colab/app_dados (copiados para app_dados/).
À esquerda ficam os nomes internos (não mude); à direita, os nomes nos arquivos.
Se a IA mudar um nome de arquivo ou de coluna, troque só aqui.
"""
import os
from pathlib import Path

# ----------------------------------------------------------------------------
# Situação dos dados
# ----------------------------------------------------------------------------
DADOS_DE_EXEMPLO = False  # True só se os arquivos forem simulados (mostra aviso amarelo)

# ----------------------------------------------------------------------------
# Pasta e arquivos (dentro de PASTA_DADOS)
# ----------------------------------------------------------------------------
# A variável de ambiente PASTA_DADOS_CENOURA aponta para outra pasta sem mexer no código.
PASTA_DADOS = Path(os.environ.get("PASTA_DADOS_CENOURA", Path(__file__).parent / "app_dados"))

ARQ_SERIE = "serie_semanal_cenoura_bh.csv"    # obrigatório: preço semanal observado
ARQ_FAIXA = "faixa_atual.csv"                 # faixa de preço para 1 e 2 semanas
ARQ_ALERTA_ATUAL = "alerta_atual.csv"         # alerta de queda, 5 produtos
ARQ_ALERTA_PLACAR = "alerta_placar.csv"       # placar IA x regra simples, alerta de queda
ARQ_FAIXA_PLACAR = "placar.csv"               # acertos da faixa de preço
ARQ_ACERTOS = "historico_acertos.csv"         # previsto x real da faixa, semana a semana
ARQ_RESUMO = "resumo_ia.json"                 # textos explicativos (opcional)

CSV_SEPARADOR = ","
CSV_DECIMAL = "."
FORMATO_DATA = None   # None = detecta sozinho

# ----------------------------------------------------------------------------
# Regras de exibição (vêm do resumo da IA; ajuste se a IA mudar)
# ----------------------------------------------------------------------------
PRODUTO_PADRAO = "CENOURA"          # filtra alerta_atual.csv
NIVEL_FAIXA = 0.80                  # a faixa é de 80%
HORIZONTES_FAIXA = [1, 2]           # semanas
ALERTA_QUEDA_LIMIAR_PCT = 15        # queda de 15% ou mais...
ALERTA_QUEDA_JANELA_SEM = 4         # ...nas próximas 4 semanas
PERIODO_PLACAR = "TESTE_FINAL"      # período oficial do placar (nunca o de desenvolvimento)
RECORTE_PLACAR = "BH_5_produtos"    # recorte mostrado no cartão do placar
TAREFA_PLACAR = "QUEDA_lg"          # tarefa do placar do alerta
NOME_IA_PLACAR = "IA"               # rótulo da IA nos placares
ROTULO_REGRA_SIMPLES = "Regra simples (nível)"

# ----------------------------------------------------------------------------
# Colunas de cada arquivo: nome interno -> nome no arquivo
# ----------------------------------------------------------------------------
COLUNAS_SERIE = {
    "data": "data",
    "preco": "preco_medio_semanal",
}
COLUNAS_FAIXA = {
    "semana_base": "semana_base",
    "base": "preco_base_R$kg",
    "horizonte": "h_semanas",
    "inferior": "faixa_min_R$kg",
    "superior": "faixa_max_R$kg",
}
COLUNAS_ALERTA_ATUAL = {
    "produto": "produto",
    "semana": "semana_base",
    "preco": "preco_atual_R$kg",
    "chance": "prob_queda_15pct_4sem",
    "chance_normal": "limiar_decisao",
    "status": "alerta_IA",
    "regra": "regra_nivel",
    "taxa_hist_pct": "taxa_hist_quedas_produto_%",
}
COLUNAS_ALERTA_PLACAR = {
    "periodo": "periodo",
    "recorte": "recorte",
    "tarefa": "tarefa",
    "n": "n",
    "ia": "IA",
    "baseline": "melhor_baseline",
    "ganho_pp": "ganho_pp",
    "ic": "IC95_ganho",
}
COLUNAS_FAIXA_PLACAR = {
    "horizonte": "h_semanas",
    "mape_hoje": "MAPE_preco_de_hoje_%",
    "mape_ia": "MAPE_melhor_IA_%",
    "melhor_ia": "melhor_IA",
    "n_semanas": "semanas_testadas",
    "dentro_faixa": "preco_real_dentro_da_faixa_%",
    "largura": "largura_mediana_faixa_%",
}
COLUNAS_ACERTOS = {
    "data": "semana_alvo",
    "horizonte": "h_semanas",
    "real": "preco_real",
    "ia": "previsao_modelo_rf",
    "dentro_faixa": "dentro_da_faixa",
}

# Textos do JSON opcional: nome interno -> chave no arquivo
CHAVES_RESUMO = {
    "texto_faixa": "texto_faixa",
    "texto_alerta": "texto_alerta",
    "texto_placar": "texto_placar",
}

# ----------------------------------------------------------------------------
# Textos fixos do site
# ----------------------------------------------------------------------------
MERCADO = "CeasaMinas (Belo Horizonte)"
FONTE = "Conab – Programa Brasileiro de Modernização do Mercado Hortigranjeiro (Prohort)"
# Boletim Hortigranjeiro, out/2026 (link conferido na pesquisa de referências). Vazio = sem link.
LINK_FONTE = "https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort/boletim-hortigranjeiro/2026/boletim-hortigranjeiro_outubro-2026"
AVISO_FINAL = "Ferramenta informativa. Não substitui a decisão do produtor."
