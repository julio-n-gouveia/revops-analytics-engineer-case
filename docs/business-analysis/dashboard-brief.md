# Brief do futuro dashboard executivo

## Objetivo
Explicar ao CEO/CRO por que o forecast de bookings de Q1 2025 foi pouco previsível e mostrar onde a operação deve investigar ou agir.

O dashboard será construído depois da validação da Forecast Bridge e de Funnel Conversion + Stage Aging.

## Narrativa
1. Resultado: bookings realizados versus forecast/target oficial, após reconciliação.
2. Forecast Bridge: oportunidades previstas e destino observado.
3. Origem dos bookings: coorte inicial versus fora da coorte.
4. Risco do pipeline: maturidade por etapa e categoria.
5. Conversão: entradas, avanços, saltos, ganhos, perdas e abertos por etapa.
6. Aging: duração estimada, intervalos e frescor do último snapshot.
7. Segment/owner drilldown: diferenças com denominadores e amostras visíveis.
8. Ações: intervenções priorizadas e métricas para acompanhar o efeito.

## Evidências atuais
- 100 das 104 perdas observadas ocorreram em Negotiation.
- Win rate em Negotiation: 46,5% entre 187 saídas resolvidas.
- Prospecting apresentou a maior mediana estimada entre episódios concluídos (21–34 dias).
- 82,0% dos últimos registros abertos tinham mais de 30 dias de defasagem.
- Diferenças por segmento são descritivas e não provam causa.

## Visuais
| Visual | Pergunta | Dependência |
|---|---|---|
| KPI cards | Quanto foi realizado e qual o gap oficial? | Definição aprovada de bookings, forecast e target |
| Forecast bridge | O que aconteceu com a coorte prevista? | Snapshots e regra de forecast |
| Bookings origin | De onde vieram os ganhos? | Coorte e bookings proxy |
| Funnel | Onde oportunidades deixam de avançar ou são perdidas? | Regras de etapa e denominadores |
| Stage aging | Onde o pipeline acumula tempo? | Snapshots, intervalos e censura |
| Snapshot freshness | Quais estados observados estão defasados? | Datas de snapshot e corte |
| Segment/owner | Onde o padrão se concentra? | Atribuição e amostras suficientes |

## Guardrails
- Não exibir moeda sem confirmação.
- Não chamar o cenário de target de 15% de meta oficial.
- Não apresentar snapshots antigos como estado atual.
- Não confundir observações com oportunidades.
- Não tratar oportunidades abertas como perdas.
- Exibir período, definição e população junto dos KPIs.
- Separar fatos, hipóteses e recomendações.
- Não transformar diferenças descritivas em explicações causais.
