# Q1 2025 — Diagnóstico inicial do forecast

## Pergunta executiva

O que comprometeu a previsibilidade do forecast de bookings no primeiro trimestre?

## Resposta curta

A coorte inicialmente prevista para fechar em Q1 apresentava baixa maturidade e baixa sustentação no forecast. Apenas 8 dos 22 bookings proxy realizados no trimestre vieram dessa coorte. Quatro oportunidades classificadas como Best Case e em Negotiation no corte inicial foram marcadas como Closed Lost. Sete oportunidades abertas tiveram a data prevista deslocada para depois do trimestre.

Esses sinais sustentam uma hipótese de baixa calibração do forecast. Ainda não identificam, sozinhos, a causa operacional.

## Escopo e regra de bookings

Período: 01/01/2025 a 31/03/2025.

Proxy adotado:
- deal_stage = Closed Won;
- close_date dentro do trimestre;
- deal_amount como valor;
- deal_id distinto como unidade.

O proxy precisa ser confirmado com o negócio. A moeda não está documentada.

## Evidências

### Bookings realizados

| Período | Ganhos | Bookings proxy |
|---|---:|---:|
| Q1 2024 | 6 | 463.147 |
| Q1 2025 | 22 | 949.347 |

O proxy cresceu aproximadamente 105% contra Q1 2024. Portanto, o relato de miss de 18% não representa uma queda absoluta de bookings contra o mesmo trimestre do ano anterior; representa um desvio contra uma previsão ou meta.

### Posição inicial do forecast

Corte: 30/12/2024. População: oportunidades cujo close_date observado no corte estava em Q1 2025.

| Indicador | Resultado |
|---|---:|
| Oportunidades na coorte | 85 |
| Valor bruto observado | 4.857.615 |
| Pipeline | 66 |
| Best Case | 19 |
| Commit | 0 |
| Prospecting + Qualification | 66 (77,6%) |

O valor bruto da coorte não deve ser interpretado como forecast ponderado. Não há probabilidades oficiais documentadas para as categorias.

### Origem dos bookings realizados

| Origem | Oportunidades | Bookings proxy | Participação |
|---|---:|---:|---:|
| Na coorte inicial de Q1 | 8 | 286.309 | 30,2% |
| Fora da coorte inicial | 14 | 663.038 | 69,8% |
| Total | 22 | 949.347 | 100,0% |

Entre os 14 ganhos fora da coorte:
- 10 foram criados depois do corte de 30/12 e somaram 452.038;
- 4 já existiam no corte, mas tinham outra data prevista, e somaram 211.000.

### Perdas na coorte

Sete oportunidades da coorte estavam marcadas como Closed Lost e tinham close_date no Q1 na metadata disponível. O valor inicial dessas oportunidades somava 735.157.

Quatro delas estavam em Negotiation e Best Case no corte de 30/12. O valor inicial somava 646.220, ou 87,9% do valor inicial das sete oportunidades.

A metadata não contém histórico completo de mudança de estágio. Portanto, a análise não determina o instante exato da perda nem seu motivo.

### Slippage

Sete oportunidades ainda abertas tiveram a última close_date observada movida para depois do fim do Q1.

| Medida | Valor |
|---|---:|
| Valor no corte inicial | 305.564 |
| Valor na última observação | 295.542 |
| Oportunidades | 7 |

### Frescor dos snapshots

| Medida | Resultado |
|---|---:|
| Coorte inicial | 85 |
| Observadas exatamente em 31/03 | 10 |
| Idade mediana da última observação | 49 dias |
| Idade máxima | 91 dias |
| Abertas na última observação disponível | 69 |
| Abertas com observação acima de 7 dias | 58 |
| Abertas com observação acima de 30 dias | 47 |

A distribuição de estágio no fim do trimestre é uma reconstrução com frescor desigual. Não deve ser apresentada como retrato exato de 31/03.

## Diagnóstico provisório

As evidências apontam para:
1. baixa maturidade da coorte inicialmente prevista para fechar;
2. classificação de Best Case em oportunidades que não se converteram;
3. deslocamento de datas previstas para além do trimestre;
4. dependência relevante de bookings originados fora da coorte inicial;
5. baixa observabilidade de parte do pipeline devido à defasagem dos snapshots.

A hipótese principal é baixa calibração do forecast. Ainda não há evidência suficiente para atribuir causalidade a um vendedor, etapa específica ou falha de execução.

## Reconciliação dos 18%

O valor bruto de targets de Q1 2025 é 588.904.091,85 e não reconcilia com os bookings proxy nem com o miss de 18% informado pelo CRO. A hipótese alternativa de crescimento trimestral de 15% não está validada como regra oficial e não deve ser usada para calcular atingimento.

O percentual de 18% permanece uma informação do briefing, não um resultado reproduzido a partir da tabela de targets.

## Próxima investigação

### Funnel Conversion + Stage Aging

Responder:
- quantas oportunidades avançam entre etapas;
- onde ocorre a maior perda de volume e valor;
- quanto tempo as oportunidades permanecem em cada etapa;
- como conversão e aging variam por responsável e segmento.

Como os snapshots são semanais, o tempo em etapa será uma estimativa por intervalo observado, com limitações de censura e transições não observadas.
