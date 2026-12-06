# Gold layer — modelo dimensional

## Objetivo

Publicar um modelo analítico reproduzível para o case RevOps / Innovatech. As tabelas são construídas a partir das views Bronze e Silver registradas no DuckDB pelo notebook `02_duckdb_modeling.ipynb`.

## Contratos de granularidade

| Objeto | Tipo | Uma linha representa | Chave |
|---|---|---|---|
| `dim_date` | Dimensão | Um dia do calendário | `date_key` |
| `dim_quarter` | Dimensão | Um trimestre presente na fonte de metas | `quarter_key` |
| `dim_owner` | Dimensão | Um responsável na fonte disponível | `owner_id` |
| `dim_deal` | Dimensão | Uma oportunidade e seus atributos descritivos | `deal_id` |
| `fact_deals` | Fato | Uma oportunidade no registro de metadata recebido | `deal_id` |
| `fact_pipeline_snapshot` | Fato periódico | Uma oportunidade em uma data de observação | `deal_id + snapshot_date_key` |
| `fact_targets` | Fato | Uma meta de um responsável em um trimestre | `quarter_key + owner_id` |

## Decisões de modelagem

1. `dim_deal` contém atributos descritivos: tipo de registro, tipo de negócio, tipo de pedido, indústria, região, porte e origem.
2. Estágio e forecast category permanecem como atributos categóricos nos fatos. Não há, nas fontes atuais, atributos de referência suficientes para justificar dimensões independentes.
3. `dim_quarter` representa diretamente o grão trimestral das metas. Não se atribui a meta a um dia arbitrário em `dim_date`.
4. `dim_owner` contém uma linha por responsável e as datas de início/fim disponíveis. Não são inventadas versões SCD2 nem mudanças históricas de carteira.
5. `fact_deals` e `fact_pipeline_snapshot` têm grãos diferentes e não devem ser unidos para somar medidas sem agregação prévia.
6. `deal_amount_reported` não é automaticamente bookings. A data de fechamento reportada não é automaticamente uma data de fechamento realizado.
7. O valor de pipeline em snapshots é semi-aditivo: pode ser agregado entre oportunidades na mesma data, mas não somado ao longo de várias datas.
8. `fact_targets` preserva `eligible_official_target`. No checkpoint atual, `scripts/build_quality_flags.py` define essa flag como constante `0` para todas as linhas. Isso é uma trava conservadora (fail-closed) até haver política comercial aprovada; não significa que a validação tenha concluído que todas as metas são inválidas. A cobertura de função (`role_coverage`) é calculada separadamente e não aprova, por si só, uma meta. Não use as metas em atingimento oficial até validar moeda, regra de atribuição e elegibilidade.
9. E-mails de responsáveis não são publicados em Gold porque não são necessários às análises deste case.

## Relacionamentos

- `dim_deal 1:N fact_pipeline_snapshot`
- `dim_deal 1:1 fact_deals` no grão atual de uma linha por oportunidade.
- `dim_owner 1:N fact_deals`
- `dim_owner 1:N fact_pipeline_snapshot`
- `dim_owner 1:N fact_targets`
- `dim_date 1:N fact_deals` e `dim_date 1:N fact_pipeline_snapshot`, em papéis de data distintos.
- `dim_quarter 1:N fact_targets`

## Limites conhecidos

- Snapshots semanais registram estados observados, não a data exata dos eventos de mudança de etapa.
- A fonte de owners não fornece histórico completo de alterações de responsável ou segmento.
- `targets_scenario_unvalidated` não é usada para construir a meta oficial.
- A semântica comercial de bookings, moeda, metas aprovadas e datas de fechamento precisa ser confirmada antes de publicar KPIs executivos.

## Execução

O notebook `notebooks/03_gold_modeling.ipynb` executa o SQL, valida granularidade, chaves, integridade referencial, reconciliação e demonstra o risco de fan-out. O SQL é idempotente e não modifica Bronze ou Silver.


## Nota sobre a flag de elegibilidade das metas

A flag `eligible_official_target` está bloqueada por padrão no script atual. Ela não é derivada de `role_coverage`; portanto, 104 flags falsas não devem ser descritas como 104 metas reprovadas pela qualidade. A cobertura calculada separadamente é 94 integral, 4 parcial, 4 posterior e 2 anterior. A aprovação oficial depende de uma regra de negócio ainda não documentada.
