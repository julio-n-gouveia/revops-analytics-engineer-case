# Dashboard brief — Innovatech Revenue Command Center

**Handoff:** Business Analytics 01–03 + LTP. Dashboard ainda não construído. [Raciocínio completo](../ltp/README.md) · [Blueprint HubSpot](../ltp/hubspot-blueprint.md) · [Diagramas](../../notebooks/07_ltp_revenue_architecture.ipynb).
Público: CRO, gestor e vendedores. Decisão: recuperar oportunidades existentes e testar governança antes de ampliar aquisição.

## Páginas e decisões

| Página | Pergunta | Visual / ação |
|---|---|---|
| Executive | Por que Q1 falhou? | Bookings proxy, forecast bridge, origem dos ganhos |
| Pipeline health | Onde negócios demoram ou se perdem? | Funnel com saídas observadas, aging, perdas |
| Q2 forecast | Estamos on track? | Bridge due/other/new vs target cenário; sensibilidade |
| Action center | O que fazer primeiro? | Fila de recuperação: 9 due Negotiation, depois demais late-stage elegíveis |
| Data quality | Quais números são confiáveis? | Frescor, cobertura, flags, dicionário |
| LTP / decision | Por que essa intervenção? | EST diagnóstico/solução e navegação para árvores e blueprint |

Apresentação de cinco minutos: três perguntas do CRO, um visual principal por pergunta. Dashboard completo suporta exploração; não apresentar todas as árvores no vídeo.

## Contratos de métricas

| Métrica | Definição / população | Fonte |
|---|---|---|
| Bookings Q1 proxy | Closed Won com close_date reportada em Q1, soma deal_amount: 22 ganhos, 949.347 | Gold fact_deals, NB04 |
| Miss Q1 | −18% relatado pelo CRO; não calculado sobre target inválido | Enunciado |
| Coorte inicial Q1 | Último snapshot aberto até 30/12/24, close_date em Q1: 85 deals, 4.857.615 | Gold fact_pipeline_snapshot, NB04 |
| Origem dos bookings | Ganhos da coorte 286.309 vs fora 663.038; 69,8% refere-se a valor | NB04 |
| Conversão trimestral | Ganhos no trimestre / população inicial elegível por estágio; distinguir definição retrospectiva NB04 da observada NB06 | NB04/06 |
| Funnel | Entradas e saídas observadas por episódio de stage; separar salto, avanço, ganho, perda e aberto | NB05 |
| Negotiation | 87/(87+100)=46,5% entre saídas resolvidas; não probabilidade trimestral | NB05 |
| Aging | Duração estimada do episódio; aberto = limite inferior observado | NB05 |
| Freshness | as_of menos última snapshot_date por deal; 365/445 estados abertos >30d em 09/06 | NB05/06 |
| Target Q2 cenário | Soma dos targets individuais Q1/24 × 1,15^5 = 1.335.541; não oficial | Gold fact_targets, NB06 |
| Pipeline due | Em 31/03/25, último estado aberto recente (<=7d), close_date em Q2; 76 deals, 4.251.979, 3,18x, 77,9% valor early stage | NB06 |
| Other existing | Mesmo corte e frescor, close_date fora de Q2; 54 deals, população disjunta | NB06 |
| Weighted forecast | Soma amount no corte × P(ganho observado no trimestre), por stage e due/other | NB06 |
| New business | Média histórica de bookings observados de novos deals não presentes na coorte inicial: 260.518 | NB06 |
| Forecast Q2 | 508.533 due + 358.349 other + 260.518 new ≈ 1.127.401; 84,4% do target cenário; gap 208.140 | NB06 |
| Recovery population | 27 deals recentes Proposal/Negotiation (16/11), 1.570.256 | NB06 |
| Sensibilidade | Soma amount × (min(1,p+delta)−p) para deals elegíveis; +15 p.p. ≈235.538 | NB06 |
| Backtest | Expanding-window, 3 holdouts, MAE/WAPE vs média histórica; usar outputs executados | NB06 |

## Camada de consumo proposta

- Gold como fonte de fatos e dimensões, notebooks 04–06 como referência de lógica de métricas. Não somar amount em múltiplos snapshots; não confundir observações com deals.
- Materializações futuras: forecast_run (run_id, as_of, quarter, model_version, target_scenario, definition_version); forecast_deal (run_id, deal_id, stage, owner, due, freshness, amount, rate, expected_bookings); forecast_summary (run_id, component, value); stage_episode (deal_id, spell_id, stage, limites temporais, outcome); decision_queue (run_id, deal_id, priority, reasons, status). São contratos candidatos, não tabelas existentes.
- Filtros: as_of, quarter, stage, categoria, owner, segmento, deal_type, source, região, indústria, tamanho, quando semanticamente válidos. Atributos finais da dimensão não são necessariamente atributos históricos.
- Separar retrospectiva Q1 e reconstrução prospectiva Q2 com corte travado 31/03. A análise BA02 até 09/06 é diagnóstica, nunca feature Q2. Excluir 50 negócios criados em agosto.
- O forecast BA03 é um proxy conservador de ganho observado cuja primeira observação Won e close_date estão no trimestre. Negócios já observados Won antes do trimestre com close_date futura não entram no pipeline aberto inicial; revisar esse tratamento antes de consolidar uma previsão de bookings oficiais. Não misturar as duas definições nem alterar retrospectivamente a série sem versionar.
- Valores deste brief são referência documental; dashboard deve calcular via camada analítica, reconciliar totais, filtros, joins, cortes e denominadores.

## Guardrails e aceite

Sem moeda documentada, meta oficial, atividades, motivos de perda, margem, capacidade ou licença HubSpot confirmadas. Não afirmar causa raiz, ROI ou incremento causal; não ranquear pessoas sem controle de mix/amostras. Não mostrar estados defasados como pipeline atual. Não criar deals fictícios para previsão de novas oportunidades. Indicadores de adoção, objeções, próximos passos, risco e margem são instrumentação futura.

Aceite: responder às três perguntas com um visual principal cada; cards reconciliados; cortes/denominadores visíveis; fatos, hipóteses e cenários distinguíveis; fila de recuperação com elegibilidade confirmável; rastreabilidade para notebooks e árvores; acesso autorizado. Nenhum dashboard ou CRM foi implantado neste checkpoint.
