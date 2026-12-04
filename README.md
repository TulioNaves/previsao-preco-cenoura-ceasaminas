# PreçoCerto: preço da cenoura na CeasaMinas

**App publicado:** https://precocerto-cenoura.streamlit.app/

**Pôster:** docs/poster_precocerto.pdf

App em Streamlit que mostra a faixa de preço esperada da cenoura na CeasaMinas (Belo Horizonte) para as próximas 1 e 2 semanas e um alerta de risco de queda forte. Também mostra um placar que compara a IA com uma regra simples e publica o resultado mesmo quando a IA não vence.

## Problema e decisão que o app apoia

Rio Paranaíba (MG) é uma região produtora de cenoura que vende para a CeasaMinas, e o preço no atacado oscila muito. O app ajuda o produtor de Rio Paranaíba a decidir **quando vender**: vender agora ou esperar uma ou duas semanas, conforme a faixa de preço esperada e o risco de queda.

## O que a tela mostra

A tela principal (**Para o produtor**) tem três cartões:

- **Faixa de preço para 1 e 2 semanas.** A faixa é estatística: ela parte do preço de hoje e aplica as variações de preço já vistas no histórico. Não é previsão de um modelo de IA. É uma faixa de 80%. Na semana de 01/11/2026 o preço base é R$ 2,25/kg, e as faixas são:
  - 1 semana: R$ 1,94 a R$ 2,61/kg;
  - 2 semanas: R$ 1,85 a R$ 2,91/kg.

  (`faixa_atual.csv`, com 230 e 229 variações históricas usadas.)
- **Alerta de queda.** Mostra a chance de o preço cair 15% ou mais nas próximas 4 semanas. O modelo é uma regressão logística, treinada num painel de 21 Ceasas e 5 produtos (alho, batata, beterraba, cebola e cenoura). Para a cenoura, na semana de 01/11/2026, a chance é de 22,5%, acima do limite do alerta de 20,7% (a frequência de quedas de 15% ou mais em 4 semanas no histórico, média de todas as Ceasas e produtos). Por isso o alerta está ligado: "risco de queda acima do normal" (`alerta_atual.csv`).
- **Placar honesto.** Compara a IA com a regra simples (nível de preço) no **teste final**, com a diferença e o intervalo de confiança de 95%. Se o intervalo inclui zero, o app mostra **empate**.

O app tem mais duas páginas: **Como sabemos que funciona**, com o placar completo e o acerto da faixa, e **Sobre**, com o problema, a fonte e as limitações.

## Dados

- **Fonte:** Conab, Programa Brasileiro de Modernização do Mercado Hortigranjeiro (Prohort): arquivos oficiais de preços diários das Ceasas (`Prohort-Dirio.txt`). Mais sobre o programa: ([Boletim Hortigranjeiro, out/2026](https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort/boletim-hortigranjeiro/2026/boletim-hortigranjeiro_outubro-2026)).
- **Série:** preço médio semanal da cenoura na CeasaMinas, em R$/kg, de 05/06/2022 a 01/11/2026 (231 semanas, `serie_semanal_cenoura_bh.csv`). Dados até outubro de 2026: a última cotação diária é de 28/10/2026, e a última semana leva o rótulo 01/11/2026 porque cada semana é fechada no domingo.
- **Origem dos CSVs:** os arquivos da pasta `app_dados/` são gerados pelos scripts do projeto, na parte de IA (`colab/app_dados`). O app só lê esses arquivos. Ele não treina modelos nem calcula previsões.

| arquivo | uso no app |
|---|---|
| `serie_semanal_cenoura_bh.csv` | preço atual e histórico (obrigatório) |
| `faixa_atual.csv` | faixa de preço de 1 e 2 semanas |
| `alerta_atual.csv` | alerta de queda da semana atual, 5 produtos |
| `alerta_placar.csv` | placar IA x regra simples do alerta |
| `placar.csv` | acerto da faixa por horizonte |
| `historico_acertos.csv` | previsto x real, semana a semana |
| `alerta_historico.csv` | histórico do alerta (ainda sem tela) |

## Resultados

Todos os números abaixo saem dos CSVs de `app_dados/`.

**Faixa de preço** (`placar.csv`):

| horizonte | semanas testadas | preço real dentro da faixa | largura mediana da faixa |
|---|---|---|---|
| 1 semana | 127 | 78,0% | 29,2% |
| 2 semanas | 126 | 77,8% | 47,1% |

Na previsão de 1 semana, a faixa acertou 78% das 127 semanas testadas. O preço de hoje, usado como previsão, errou em média menos que o melhor modelo testado (ARIMA): MAPE de 9,6% contra 10,1% em 1 semana e de 14,5% contra 14,8% em 2 semanas.

**Alerta de queda, teste final, recorte de 5 produtos na CeasaMinas** (`alerta_placar.csv`, n = 245):

| | acurácia balanceada |
|---|---|
| IA | 69,1% |
| Regra simples (nível) | 69,8% |
| Diferença (IA − regra) | −0,7 p.p., IC95 de −11,0 a +3,1 p.p. |

O intervalo inclui zero, então o resultado é **empate**: a IA não superou a regra simples no teste final.

## Reprodução dos resultados

A pasta `notebook/` tem o notebook de reprodução, `PrecoCerto_reproducao_revisado_executado.ipynb`, e os 2 CSVs que ele usa: `serie_semanal_cenoura_bh.csv` e `painel_semanal.csv`. O notebook já vem executado, então dá para ler os resultados sem rodar nada.

Para rodar de novo no Google Colab:

1. Abra o notebook no Colab (*Arquivo > Fazer upload de notebook*).
2. Na barra lateral, clique no ícone de pasta e depois em *Fazer upload*. Envie os 2 CSVs da pasta `notebook/`.
3. Rode tudo (*Ambiente de execução > Executar tudo*).

**Arquivos oficiais do Prohort:** os arquivos da Conab não estão no repositório, porque são grandes demais (mais de 100 MB). O arquivo diário, `Prohort-Dirio.txt`, tem cerca de 180 MB. Eles vêm do site da Conab, no Programa Brasileiro de Modernização do Mercado Hortigranjeiro (Prohort): https://www.gov.br/conab/pt-br/atuacao/informacoes-agropecuarias/hortigranjeiros-prohort/arquivo-de-dados/arquivos-de-dados (acesso em 29 nov. 2026). Para refazer tudo a partir desses dados oficiais, o notebook explica o caminho: deixe `Prohort-Dirio.txt` no Google Drive, monte o Drive na célula indicada e troque `USAR_ARQUIVOS_OFICIAIS` para `True`.

## Limitações e uso responsável

- **A IA não superou a regra simples.** No teste final, o alerta empatou com a regra, e o preço de hoje errou menos que o melhor modelo. O app mostra esse resultado sem esconder nada.
- **A série é curta:** 231 semanas de um mercado só. O teste final tem 49 semanas no recorte só de cenoura, e por isso os intervalos de confiança são largos.
- **É preço de atacado, não o preço pago ao produtor.** Frete, comissões e classificação reduzem o valor recebido na roça.
- **Choques inesperados**, como chuva, geada, greve, frete ou oferta de outras regiões, podem mover o preço de um jeito que o histórico não mostra.
- **O app não substitui o julgamento do produtor.** É uma ferramenta informativa para apoiar a decisão, não uma recomendação de venda.

## Como rodar

Com internet, uma vez só:

```bash
python -m pip install -r requirements.txt
```

Depois, mesmo sem internet:

```bash
python -m streamlit run app.py
```

Abra http://localhost:8501. O app funciona offline e não faz nenhum pedido à internet: os gráficos (Plotly) vêm junto com o Streamlit, o texto usa as fontes do sistema, o ícone da aba é um arquivo local (`assets/icone.png`), e a coleta de estatísticas de uso fica desligada em `.streamlit/config.toml`.

Para usar outra pasta de dados sem mexer no código, defina a variável de ambiente `PASTA_DADOS_CENOURA` com o caminho da pasta.

## Rodar com Docker

Com o Docker instalado e aberto, na pasta do projeto:

```bash
docker build -t precocerto .
docker run -p 8501:8501 precocerto
```

Depois abra http://localhost:8501. O build precisa de internet, para baixar a imagem do Python e as dependências; depois disso o contêiner roda offline.

## Estrutura de pastas

```
app.py                  ponto de entrada (navegação entre as páginas)
config.py               nomes de arquivos, colunas, regras de exibição e textos fixos
dados.py                toda a leitura dos arquivos
exibicao.py             cores, CSS do visual e formatação de R$, % e p.p.
paginas/produtor.py     tela do produtor (3 cartões)
paginas/avaliacao.py    "Como sabemos que funciona"
paginas/sobre.py        "Sobre"
app_dados/              CSVs gerados pelos scripts do projeto
assets/icone.png        ícone da aba do navegador (arquivo local)
notebook/               notebook de reprodução (executado) e os 2 CSVs que ele usa
docs/                   pôster do projeto (poster_precocerto.pdf)
telas/                  capturas de tela
pacote_para_ia/         cópia de config.py, dados.py e da tela, para a parte de IA
.streamlit/config.toml  tema e configuração offline
requirements.txt        dependências
Dockerfile              imagem Docker do app
.dockerignore           arquivos que ficam fora da imagem
LEIAME.md               notas técnicas do app
```

## Autores e disciplina

- **Autores:** Antônio E. Guedes e Túlio Naves
- **Disciplina:** SIN 323 – Inteligência Artificial, Universidade Federal de Viçosa (UFV), Campus Rio Paranaíba
- **Professora:** Larissa Ferreira Rodrigues Moreira
- **Semestre:** 2026/2
