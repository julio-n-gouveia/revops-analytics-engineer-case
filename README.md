# RevOps Analytics Engineer Case Study

Projeto de Analytics Engineering e Business Analytics aplicado ao pipeline comercial da Innovatech.

## Objetivo

Investigar por que o forecast de bookings de Q1 ficou 18% abaixo do esperado, construir uma base analítica rastreável e transformar as evidências em uma narrativa executiva que possa ser apresentada em um dashboard.

O projeto separa duas perguntas:

1. **Data Engineering:** os dados estão preservados, preparados, relacionados e disponíveis em um modelo analítico confiável?
2. **Business Analytics:** o que aconteceu no pipeline, quais sinais explicam o forecast e onde a operação pode melhorar?

## Estado atual

### Data Engineering

- Bronze: extração preservada das quatro abas da fonte.
- Data Profiling e Data Quality: executados e documentados.
- Silver: datas tratadas de forma rastreável e flags de qualidade em tabelas auxiliares.
- DuckDB: views Bronze/Silver e warehouse local reproduzível.
- Gold: dimensões e fatos implementados com contratos de granularidade e testes.

A conclusão da etapa de Data Engineering é **aprovado com restrições para modelagem e uso analítico**. A estrutura técnica não certifica a semântica comercial de bookings, forecast, target ou moeda.

### Business Analytics — Q1 2025

A investigação foi reorganizada em torno da pergunta do CRO. A primeira análise é uma Forecast Bridge:

- 22 bookings proxy em Q1 2025, totalizando 949.347.
- 85 oportunidades estavam previstas para fechar em Q1 na fotografia de 30/12/2024.
- 66 das 85 (77,6%) estavam em Prospecting ou Qualification.
- Apenas 8 dos 22 bookings realizados pertenciam à coorte inicial.
- Os outros 14 bookings somaram 663.038 (69,8% do total).
- Quatro oportunidades classificadas como Best Case e em Negotiation no corte inicial foram marcadas como Closed Lost, com 646.220 de valor inicial.
- Sete oportunidades abertas tiveram a data prevista movida para depois do Q1.
- A idade mediana da última observação da coorte no corte de Q1 foi 49 dias; apenas 10 de 85 oportunidades tinham snapshot em 31/03.

Esses achados indicam baixa calibração do forecast e baixa maturidade da coorte inicial. Ainda não provam a causa operacional. A próxima investigação é **Funnel Conversion + Stage Aging**.

O miss oficial de 18% ainda não foi reconciliado. A tabela de targets apresenta uma anomalia de escala e não há uma regra aprovada de target/forecast no material disponível.

## Arquitetura do projeto

O projeto usa uma arquitetura em camadas, com separação de responsabilidades:

- **Medallion:** Bronze → Silver → Gold.
- **Código reutilizável:** funções Python em src/.
- **Notebooks:** narrativa, execução, visualização e interpretação.
- **Scripts:** transformações repetíveis.
- **Tests:** contratos e reconciliações automatizadas.
- **Docs:** decisões de arquitetura, definições e resultados para stakeholders.

Detalhes: [docs/architecture.md](docs/architecture.md).

## Estrutura

```text
.
├── data/
│   ├── bronze/                 # Fontes preservadas
│   ├── silver/                 # Dados tratados e flags
│   └── warehouse/              # DuckDB local, não versionado
├── docs/
│   ├── architecture.md
│   └── business-analysis/
│       ├── q1-forecast-diagnostic.md
│       └── dashboard-brief.md
├── models/
│   └── gold/                   # SQL e documentação do modelo dimensional
├── notebooks/
│   ├── 01_data_profiling_quality.ipynb
│   ├── 02_duckdb_modeling.ipynb
│   ├── 03_gold_modeling.ipynb
│   └── 04_business_analysis.ipynb
├── scripts/
│   └── build_quality_flags.py
├── src/
│   └── revops_analytics/       # Lógica Python reutilizável
└── tests/                      # Testes automatizados
```

## Como executar

Requer Python 3.12 ou compatível com as dependências declaradas.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
python -m pytest -q
```

Execute os notebooks na ordem:

1. `notebooks/01_data_profiling_quality.ipynb`
2. `notebooks/02_duckdb_modeling.ipynb`
3. `notebooks/03_gold_modeling.ipynb`
4. `notebooks/04_business_analysis.ipynb`

O workflow do GitHub Actions executa os notebooks, valida os testes e salva os outputs nos arquivos versionados.

## Próxima etapa

Construir a análise de conversão entre etapas e tempo de permanência (Stage Aging). Só depois de validar esses resultados vamos consolidar a narrativa executiva e construir o dashboard para o cliente.

## Definições e limitações

- Os valores financeiros não possuem moeda documentada.
- Bookings é tratado provisoriamente como Closed Won + close_date no período + deal_amount.
- Snapshots são observações semanais, não eventos com timestamp exato.
- O cenário alternativo de targets não é uma meta aprovada.
- Nenhuma conclusão causal deve ser apresentada sem evidência operacional adicional.
