# Site da previsão do preço da cenoura

Site em Streamlit (Python), rodando sobre os dados reais de `colab/app_dados` (copiados para `app_dados/`).

1. **Para o produtor** (tela principal), com três cartões:
   - **Faixa de preço esperada:** base R$ 2,25/kg e faixa de 80% para 1 e 2 semanas, com gráfico.
   - **Alerta de queda:** chance de queda de 15% ou mais em 4 semanas (22,5% hoje; o alerta dispara acima de 20,7%, média de todas as Ceasas e produtos).
   - **Placar:** IA e regra simples no teste final (recorte BH 5 produtos), com a diferença e o intervalo de 95%. Hoje o intervalo inclui zero, então é empate.
2. **Como sabemos que funciona:** placar completo de todos os recortes, acerto da faixa por horizonte e previsto x real de 1 semana.
3. **Sobre:** problema, fonte dos dados, como ler os resultados e limitações.

## Princípios

- **Só exibe, nunca treina.** Lê os arquivos prontos e mostra o que estiver neles. A única conta é a data-alvo da faixa (semana-base + horizonte em semanas).
- **Fácil de adaptar.** Nomes de arquivos, colunas, regras de exibição (nível da faixa, limiar de queda, período e recorte do placar) ficam em `config.py`. Toda a leitura fica em `dados.py`. As telas não abrem arquivo.
- **Funciona sem dados opcionais.** Se faltar um arquivo ou uma coluna opcional, a parte correspondente some ou mostra "ainda não foi entregue". Testado com só a série de preços e a faixa.
- **100% offline.** Gráficos (Plotly) vêm com o Streamlit e o texto usa as fontes do sistema. Não há emojis nem ícones `:material/...:`, porque o Streamlit busca na internet o desenho dos ícones Material usados na aba. O ícone da aba é um arquivo local (`assets/icone.png`). Estatísticas de uso desligadas em `.streamlit/config.toml`. O teste foi feito bloqueando qualquer endereço externo, e nenhuma página tentou acessar a internet.

## Como rodar

Com internet, uma vez:

```bash
pip install -r requirements.txt
```

Sem internet:

```bash
streamlit run app.py
```

Abra http://localhost:8501. Para usar outra pasta de dados, sem mexer no código:

```bash
PASTA_DADOS_CENOURA=/caminho/da/pasta streamlit run app.py
```

## Arquivos de dados (`app_dados/`)

| arquivo | obrigatório? | uso no site |
|---|---|---|
| `serie_semanal_cenoura_bh.csv` | sim | preço atual e gráficos de histórico |
| `faixa_atual.csv` | não | cartão da faixa de preço |
| `alerta_atual.csv` | não | cartão do alerta de queda (filtra `PRODUTO_PADRAO`, hoje CENOURA) |
| `alerta_placar.csv` | não | placar IA x regra simples (filtra `PERIODO_PLACAR`, `RECORTE_PLACAR`, `TAREFA_PLACAR`) |
| `placar.csv` | não | acerto da faixa por horizonte |
| `historico_acertos.csv` | não | previsto x real de 1 semana |
| `resumo_ia.json` | não | textos explicativos (opcional) |
| `alerta_historico.csv` | não usado | histórico do alerta para os 5 produtos; não há tela para ele ainda |

Os arquivos `MUDANCAS_APP.md` e `validacao_horizonte/` não fazem parte do site.

## Pontos para revisão antes da apresentação

- **Data da cotação (resolvido):** os dados vão até outubro de 2026: a última cotação diária é de 28/10/2026, e a última semana leva o rótulo 01/11/2026 porque cada semana é fechada no domingo. O site mostra a semana do arquivo, 01/11/2026.
- **Placar:** no recorte de 5 produtos, a IA fica 0,7 p.p. abaixo da regra simples, e o intervalo inclui zero. No recorte só de cenoura, a IA fica 1,1 p.p. à frente, com intervalo de −25 a +15,8. Os dois são empate estatístico.
- **Faixa:** o erro médio do preço de hoje ficou um pouco abaixo do erro do melhor modelo (ARIMA) nos dois horizontes. A página "Como sabemos que funciona" mostra isso.

## Quando os dados mudarem

1. Substitua os arquivos em `app_dados/` (ou aponte `PASTA_DADOS_CENOURA`).
2. Se nomes de arquivos ou colunas mudarem, ajuste `config.py`.
3. Se o formato mudar muito, ajuste `dados.py`. As telas não precisam mudar.

## Arquivos do projeto

```
app.py                  ponto de entrada (navegação)
config.py               arquivos, colunas, regras de exibição, textos fixos  ← ajustar
dados.py                toda a leitura dos arquivos                          ← ajustar se o formato mudar
exibicao.py             cores, CSS do visual e formatação de R$, % e p.p.
paginas/produtor.py     tela do produtor (3 cartões)
paginas/avaliacao.py    "Como sabemos que funciona"
paginas/sobre.py        "Sobre"
app_dados/              dados reais (cópia de colab/app_dados)
assets/icone.png        ícone da aba do navegador (arquivo local)
telas/                  capturas de tela
pacote_para_ia/         config.py, dados.py e a tela, para enviar à parte de IA
.streamlit/config.toml  tema claro, sem marca, sem estatísticas de uso
```
