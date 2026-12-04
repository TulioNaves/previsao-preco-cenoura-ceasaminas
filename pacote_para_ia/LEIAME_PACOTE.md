# Pacote para a parte de IA

Arquivos do site, já ligados aos CSVs reais de `colab/app_dados`:

- `config.py`: nomes de arquivos e colunas, nível da faixa (80%), horizontes (1 e 2 semanas), limiar e janela do alerta (15% em 4 semanas), produto (CENOURA), período e recorte do placar (TESTE_FINAL, BH_5_produtos). Quase tudo que muda fica aqui.
- `dados.py`: toda a leitura dos arquivos. Os parsers de texto (`acur.bal 69.1%`, `[-11.0; 3.1]`) estão aqui.
- `exibicao.py`: cores, CSS do visual (só fontes do sistema, sem recursos externos) e formatação de R$, % e p.p. O `app.py` do site chama `aplicar_estilo()`; sem ele a tela funciona, só sem o CSS.
- `paginas/produtor.py`: tela do produtor, com os três cartões. Lê só o que `dados.py` entrega.

Pontos que a IA pode confirmar:
1. A data da cotação (resolvido): os dados vão até outubro de 2026: a última cotação diária é de 28/10/2026, e a última semana leva o rótulo 01/11/2026 porque cada semana é fechada no domingo. O site mostra a semana do arquivo, 01/11/2026.
2. O intervalo do placar no recorte BH_5_produtos inclui zero, então o site mostra "Empate".
3. Os textos do `resumo_ia.json`, se houver, aparecem como estão. Hoje o arquivo não existe, e o site funciona sem ele.

Regras que continuam valendo: o app roda offline, não treina modelo nem calcula previsão, e funciona quando faltam dados opcionais. Não use emojis nem ícones `:material/...:` (o Streamlit busca na internet o desenho dos ícones Material usados na aba); o ícone da aba é o arquivo local `assets/icone.png`, definido no `app.py`.

Para testar com outra pasta:

    PASTA_DADOS_CENOURA=/caminho/para/a/pasta streamlit run app.py
