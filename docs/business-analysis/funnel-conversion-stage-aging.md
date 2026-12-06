# Funnel Conversion & Stage Aging — Q1 forecast investigation

## Pergunta
Em quais etapas o pipeline perde oportunidades e em quais etapas elas permanecem por mais tempo?

## Definições
- Unidade: episódio contínuo de uma oportunidade em uma etapa.
- Conversão: avanço observado. Saltos, ganhos, perdas e oportunidades abertas são separados.
- Win rate em Negotiation: Closed Won / (Closed Won + Closed Lost).
- Valor: primeiro amount observado por oportunidade naquela etapa. Moeda não documentada.
- Aging: intervalo estimado entre entrada e saída. Snapshots semanais não revelam timestamps exatos.
- Episódios sem próxima etapa observada são incompletos, não perdas.

## Cobertura
| Indicador | Resultado |
|---|---:|
| Oportunidades com snapshots | 650 |
| Observações | 8.321 |
| Datas de snapshot | 76 |
| Intervalo entre snapshots consecutivos | 7 dias |
| Episódios de etapa | 2.041 |
| Regressões observadas | 0 |
| Oportunidades sem snapshots | 50, todas criadas após 09/06/2025 |

Todas as oportunidades com histórico começam em Prospecting.

## Funnel conversion
| Etapa | Entraram | Saídas observadas | Próxima etapa | Saltos | Ganhos | Perdidas | Última observação ainda aberta |
|---|---:|---:|---:|---:|---:|---:|---:|
| Prospecting | 650 | 521 | 503 | 12 | 4 | 2 | 129 |
| Qualification | 503 | 399 | 390 | 9 | 0 | 0 | 104 |
| Proposal | 399 | 284 | 272 | 0 | 10 | 2 | 115 |
| Negotiation | 284 | 187 | 0 | 0 | 87 | 100 | 97 |

100 das 104 perdas observadas (96,2%) ocorreram em Negotiation. Entre 187 saídas observadas de Negotiation, 87 foram ganhos e 100 perdas. A win rate entre resultados resolvidos foi 46,5%. Outras 97 oportunidades ainda não tinham uma saída observada.

## Stage aging
| Etapa | Episódios concluídos | Mediana: limite inferior–superior | P75: limite inferior–superior |
|---|---:|---:|---:|
| Prospecting | 521 | 21–34 dias | 42–54 dias |
| Qualification | 399 | 14–28 dias | 28–42 dias |
| Proposal | 284 | 14–28 dias | 28–42 dias |
| Negotiation | 187 | 14–28 dias | 21–35 dias |

Prospecting tem o maior tempo mediano estimado entre episódios concluídos. Isso é um sinal de demora, mas não prova gargalo. Em Negotiation, a mediana de duração estimada é igual para ganhos e perdas (14–28 dias).

## Frescor das oportunidades abertas
Último snapshot: 09/06/2025.

| Indicador | Resultado |
|---|---:|
| Oportunidades cujo último estágio observado era aberto | 445 |
| Último snapshot há mais de 30 dias | 365 (82,0%) |
| Último snapshot nos últimos 7 dias da cobertura | 64 (14,4%) |
| Defasagem mediana do último snapshot | 182 dias |

Não é possível apresentar esses últimos estágios como retrato atual do pipeline. A duração de um episódio aberto é um limite inferior na última observação, não o aging atual.

## Negotiation por segmento
| Segmento | Entraram | Saídas observadas | Ganhos | Perdidas | Abertas | Win rate entre resolvidas |
|---|---:|---:|---:|---:|---:|---:|
| Enterprise | 29 | 19 | 6 | 13 | 10 | 31,6% |
| Mid-Market | 92 | 60 | 33 | 27 | 32 | 55,0% |
| SMB | 112 | 80 | 35 | 45 | 32 | 43,8% |
| Strategic | 51 | 28 | 13 | 15 | 23 | 46,4% |

São diferenças descritivas, não causais. Enterprise tem 19 saídas resolvidas e Strategic 28. Não ranquear responsáveis sem controlar mix, território, amostra e regras de atribuição.

## Relação com a Forecast Bridge de Q1
Na fotografia de 30/12/2024, nove oportunidades da coorte prevista para Q1 estavam em Negotiation. O histórico mostra quatro ganhos, quatro perdas e uma sem snapshot posterior dentro do trimestre.

A coorte tinha 85 oportunidades; 77 tiveram pelo menos uma observação em Q1, mas somente dez foram observadas exatamente em 31/03. A idade mediana da última observação em Q1 foi 49 dias.

## Diagnóstico provisório
1. Maior concentração de perdas: Negotiation.
2. Maior tempo entre episódios concluídos: Prospecting.
3. Maior limitação de observabilidade: oportunidades abertas com snapshots defasados.
4. Variação por segmento precisa de investigação; não prova causa.

## Próxima investigação
Investigar perdas de Negotiation por motivo, tipo de negócio, origem, indústria e responsável. Verificar registros de atividade, cadência, SLA, objeções e aprovação comercial. Depois, usar Logical Thinking Process para testar relações causais.

## Artefatos
- Notebook: \`notebooks/05_funnel_conversion_stage_aging.ipynb\`
- Código: \`src/revops_analytics/business_analysis/funnel.py\`
- Testes: \`tests/test_funnel_analysis.py\`
