# Brief do futuro dashboard executivo

## Objetivo

Explicar ao CEO/CRO por que o forecast de bookings de Q1 2025 foi pouco previsível e mostrar onde a operação deve investigar ou agir.

O dashboard será construído depois da análise de Funnel Conversion + Stage Aging. Não deve antecipar causas que ainda não foram testadas.

## Narrativa sugerida

1. **Resultado:** bookings realizados versus forecast/target oficial, somente após reconciliação das definições.
2. **Forecast Bridge:** oportunidades que estavam previstas para o trimestre e o destino observado.
3. **Origem dos bookings:** quanto veio da coorte inicial e quanto veio de oportunidades fora dela.
4. **Risco do pipeline:** maturidade por etapa e categoria de forecast.
5. **Conversão:** taxas entre etapas, por coorte e período comparável.
6. **Aging:** tempo estimado em cada etapa e oportunidades sem atualização.
7. **Drivers:** cortes por responsável, segmento, origem e tipo de negócio, quando os denominadores forem suficientes.
8. **Ações:** intervenções priorizadas e métricas para acompanhar o efeito.

## Visuais planejados

| Visual | Pergunta que responde | Dependência |
|---|---|---|
| KPI cards | Quanto foi realizado e qual o gap oficial? | Definição aprovada de bookings, forecast e target |
| Forecast bridge | O que aconteceu com a coorte prevista? | Forecast snapshots e regras de classificação |
| Bookings origin | De onde vieram os ganhos do trimestre? | Coorte de forecast e bookings proxy |
| Funnel | Onde oportunidades deixam de avançar? | Regras de estágio e população comparável |
| Stage aging | Onde o pipeline acumula tempo? | Snapshots, frequência e regra de censura |
| Segment/owner drilldown | Onde o padrão se concentra? | Cadastro e atribuição histórica confiável |

## Guardrails de comunicação

- Não exibir moeda sem confirmação.
- Não chamar o cenário de target de 15% de meta oficial.
- Não apresentar snapshots antigos como estado atual.
- Não confundir volume de observações com quantidade de oportunidades.
- Não afirmar causa raiz a partir de correlação ou concentração isolada.
- Exibir período, definição e população junto dos KPIs.
- Separar fatos, hipóteses e recomendações.
