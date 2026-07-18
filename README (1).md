# Análise da Produção Agrícola Brasileira (2015–2024)

Projeto de análise exploratória de dados sobre a evolução da produção agrícola
no Brasil, com foco em soja, milho, café e cana-de-açúcar, comparando regiões
do país ao longo de 10 anos.

> **Nota sobre os dados:** este projeto usa uma base **sintética**, construída em
> Python para reproduzir padrões realistas de crescimento de produção e
> produtividade por cultura e região (a variação segue proporções semelhantes às
> observadas em séries históricas públicas, como as da CONAB e do IBGE).
> A ideia é demonstrar o processo de análise; para uma versão com dados 100%
> reais, os mesmos scripts podem ser reaplicados a bases da CONAB/IBGE.

## Pergunta de negócio
Como a produção e a produtividade agrícola evoluíram entre 2015 e 2024, e quais
culturas e regiões apresentam o crescimento mais consistente?

## O que foi feito
1. Geração/organização da base em `producao_agricola.csv` (ano, cultura, região,
   produção, área plantada, produtividade).
2. Análise exploratória com **pandas**.
3. Visualizações com **matplotlib**:
   - Evolução da produção nacional por cultura (2015–2024)
   - Produtividade média por região em 2024
   - Participação de cada cultura na produção total de 2024

## Principais achados
- A **soja** foi a cultura com maior crescimento acumulado no período (+62,5%),
  seguida por milho (+37,1%), cana-de-açúcar (+25,7%) e café (+11%).
- Em 2024, a região **Sul** apresentou a maior produtividade média
  (3,25 ton/ha), seguida de perto pelo Sudeste (3,21 ton/ha).
- O Centro-Oeste concentra a maior parte do volume de produção, mas não lidera
  em produtividade por hectare — sugerindo ganhos possíveis via tecnologia e
  manejo, não apenas expansão de área.

## Como reproduzir
```bash
pip install pandas matplotlib
python gerar_dados.py   # gera a base
python analise.py       # gera os gráficos e imprime os insights
```

## Arquivos
- `gerar_dados.py` — geração da base sintética
- `analise.py` — análise exploratória e gráficos
- `producao_agricola.csv` — base de dados
- `evolucao_producao.png`, `produtividade_regiao.png`, `participacao_culturas.png`

## Próximos passos
- Substituir a base sintética por dados reais da CONAB/IBGE.
- Adicionar análise de correlação entre clima (chuva/temperatura) e produtividade.
