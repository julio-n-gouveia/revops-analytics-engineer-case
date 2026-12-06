# Blueprint técnico — Revenue Intelligence & Execution no HubSpot

**Proposta, não implantação.** Referência de arquitetura: Sales Hub Professional, com recursos/limites por edição, permissões, sandbox e integrações a verificar no portal. Não presumir licença nem que HubSpot seja o CRM efetivo da Innovatech. Escopo = aquisição até Closed Won. IDs e campos abaixo são candidatos; preservar propriedades e automações existentes após auditoria. Nenhum token, credencial ou dado pessoal deve ser publicado.

## 1. PRT técnica: contratos, dependências e aceite

| IO | Obstáculo a superar | Estado verificável / aceite | Dono proposto | Pré-requisito |
|---|---|---|---|---|
| IO-T01 | Histórico separado e IDs divergentes | Chave externa única, mapeamento de pipeline/owner, contagens/valores reconciliados, ingestão incremental e teste de reexecução | Data/RevOps | Acesso, sponsor, licença, segurança |
| IO-T02 | Evidências de compra e riscos sem contrato | Dicionário e autoridade de escrita aprovados; tipos, nulos, timestamps, valores e permissões testados | RevOps/Sales | T01 |
| IO-T03 | Critérios de avanço não verificados | Regras RFI aprovadas por rota; UI, API, importação e workflows testados; exceções auditadas | Sales manager/RevOps | T02 |
| IO-T04 | Risco pouco observável | Indicadores de aging, slippage, evidência ausente e freshness testados; score versionado, desconhecidos separados | Data/RevOps | T02 |
| IO-T05 | Intervenção tardia | Tarefas únicas por evento, reavaliação/cancelamento, alertas e logs; nenhum negócio encerrado recebe tarefa ativa indevida | RevOps | T03/T04 |
| IO-T06 | Metas e previsão sem homologação | Finance aprova target/bookings; forecast nativo e analítico comparáveis com mesma janela, moeda e coorte; erro e viés monitorados | CRO/Finance/Data | T01/T03 |
| IO-T07 | Adoção e capacidade incertas | Playbooks e papéis aprovados, treinamento e amostra de uso; capacidade não degradada | Sales Enablement | T03 |
| IO-T08 | Risco de efeitos colaterais | Piloto aceito, monitoramento e rollback testados; aquisição, margem e capacidade preservadas | Sponsor/RevOps | T05/T06/T07 |

Recuperação imediata: revisar os 27 negócios finais após reconciliação de estado e acesso. Não aguardar implantação completa. A PRT técnica não substitui a validação causal de H2.

## 2. Modelo de integração e propriedade dos dados

- HubSpot Deals → Gold fact_deals, snapshots e eventos de alteração → fact_pipeline_snapshot, owners → dim_owner, metas aprovadas → fact_targets. Os objetos do CRM possuem grão diferente dos fatos temporais.
- Mapeamento de IDs com tabela de correspondência; não presumir que deal_id sintético é ID nativo. Usar IDs estáveis de pipeline/stage (labels podem mudar). Mapear associações e proprietários, preservar rotas de venda. Não importar dados históricos do case como deals ativos.
- Ler APIs de CRM com escopos mínimos; paginar, capturar updated_at e histórico de propriedades quando disponível; extrair incrementalmente com janela de sobreposição e checkpoint. Webhooks onde disponíveis + snapshots/reconciliação periódica para cobrir atrasos e falhas. Preservar timestamp de observação, evento e ingestão separados. Backfill com validação, não inventar datas históricas.
- Bronze imutável (raw/payload e metadados), Silver normalizada (tipos, IDs, flags, timezone e qualidade), Gold dimensional (contratos e agregações). DuckDB/SQL/Python = stack do case; produção pode exigir storage/warehouse compartilhado e orquestração confiável. n8n proposto para orquestrar, não obrigatório.
- Write-back idempotente apenas nas propriedades analíticas autorizadas, chave por deal/versão/período/as_of. Validar freshness, comparar valores antes de escrever, readback e log. Não sobrescrever amount, close date, etapa, probabilidade nativa ou notas do vendedor automaticamente. Retries limitados, backoff para rate limits, fila de erro, alertas e rollback. Segredos em cofre, controle de acesso e retenção conforme política.

## 3. Data contract proposto

| Campo | Tipo / unidade | Autoridade | Semântica |
|---|---|---|---|
| revops_deal_id | texto único (quando suportado) | integração | chave externa, não substitui ID nativo |
| revops_health_score | número 0–100 | modelo de regras | risco maior = pontuação maior; não é probabilidade |
| revops_win_probability | decimal 0–1 | modelo analítico | P(ganho observado dentro do horizonte), registrar formato de exibição |
| revops_expected_bookings | número | modelo | amount no corte × probabilidade; moeda aprovada |
| revops_forecast_period | texto YYYY-Qn | modelo | período alvo |
| revops_risk_reason | enum múltiplo | regras | causas sinalizadas, não causas comprovadas |
| revops_slippage_count | inteiro | histórico | extensão de close date entre observações abertas consecutivas |
| revops_model_version | texto | modelo | versão de regras/calibração |
| revops_last_evaluation | datetime UTC | modelo | as_of do cálculo, não data de atualização do deal |
| revops_data_status | enum | integração | atual / defasado / incompleto / não avaliado |
| situação, dor, impacto, evento crítico, decisor, critério e processo de decisão | texto/enum/data/associação | vendedor | SPICED; campos mínimos aprovados por etapa |
| próximo passo, data, evidência, impedimento, motivo da perda | nativo quando existente; complementar se necessário | vendedor/gestor | evidência de compra e plano de ação; desconhecido explícito |

Reutilizar propriedades nativas (ID, stage, owner, amount, close date, atividades, tempo de etapa) quando disponíveis. Campos adicionais somente se lacuna real. Tipos internos de API e IDs de propriedades verificados no portal. Snapshot/versionamento no warehouse: o último valor no CRM não substitui série histórica.

## 4. Pipeline Governance (RFI)

Manter nomes observados no case até validar com Sales. Ação do vendedor não equivale a avanço do comprador. R = requerido na rota, F = fato observável, I = auditável; candidatos ainda não aprovados.

| Etapa atual | Ação | Evidência proposta de saída | Registro |
|---|---|---|---|
| Prospecting | Investigar aderência e contato | Comprador aceita explorar necessidade | resposta/atividade associada |
| Qualification | Diagnosticar contexto e impacto | Comprador confirma problema e intenção de avaliar solução | SPICED + confirmação |
| Proposal | Apresentar solução e validar impacto | Comprador confirma avaliação, critérios e próximos passos | proposta + aceite/reunião |
| Negotiation | Resolver impedimentos | compromisso formal de compra | documento/aceite conforme contrato de bookings |
| Closed Won | Registrar venda | evento de booking aprovado | ID do contrato/pedido ou prova aceita |
| Closed Lost | Encerrar quando aplicável | motivo e contexto de perda documentados | motivo nativo + evidência; desconhecido explícito |

Regras de entrada/saída, saltos, retrocessos, reaberturas, exceções e rotas (new, upsell, cross-sell) dependem da operação real. Testar propriedades condicionais e regras de pipeline nos diferentes canais de escrita; se não houver enforcement universal, auditoria/alerta de inconformidade. Evitar movimentação automática de etapa com base apenas em e-mail enviado, score ou tarefa concluída.

## 5. Deal Health e forecast

MVP de risco: aging elevado (25), slippage repetido (25), próximo passo ausente (20), decisor não identificado (15), objeção crítica em aberto (15). Pesos 0–100 ilustrativos, não calibrados. Limiares candidatos: <30, 30–69, >=70. Não confundir ausência de informação com ausência de risco; separar status incompleto, defasado e não avaliado. Aging: medir tempo observado no episódio e calibrar por stage/segmento usando histórico e capacidade; não transformar percentil em SLA aprovado. Revisar false positives, alert fatigue e efeito incremental. Prioridade por potencial de ganho no prazo, valor, viabilidade e ação disponível, não só score.

Forecast nativo = perspectiva do vendedor/gestor, categorias e pipeline; modelo analítico = probabilidade dentro de horizonte, não probabilidade eventual. Preservar campos nativos de categoria/probabilidade. Calibração histórica por due/other e estágio, backtesting expanding-window, versão e janela. Projeção de oportunidades futuras permanece fora dos deals; comparar total esperado de pipeline existente + projeção de geração futura, sem duplicidade. O case não tem moeda/target oficial: homologar antes da produção. Ver notebook 06; não copiar probabilidades de Q2 2025 para CRM de produção sem recalibração.

## 6. Workflows (nativo quando viável, externo quando necessário)

| ID | Gatilho | Intervenção | Saída/controle |
|---|---|---|---|
| WF01 Stage Aging | aberto e aging acima de limite calibrado | tarefa de revisão ao responsável | sair/encerrar alerta ao mudar etapa, resolver risco ou fechar |
| WF02 Slippage | close date estendida | registrar evento, pedir justificativa, revisar previsão | revalidar data e contexto; deduplicar por evento; histórico externo se necessário |
| WF03 Negotiation Recovery | prioridade alta e impedimento acionável | revisão conjunta com gestor e plano de fechamento | resolução, ganho, perda ou impossibilidade no prazo |
| WF04 Next Step | aberto e próximo passo inválido/ausente | tarefa de definição de ação e prazo | próximo passo verificado ou negócio encerrado |
| WF05 Lost Deal Intelligence | Closed Lost | coletar motivo e contexto | informação completa ou exceção registrada |

Reinscrição controlada, cooldown, deduplicação por deal/regra/evento, atualização/cancelamento de tarefas obsoletas quando viável, logs e tratamento de falhas. Sem contato automatizado ao comprador sem aprovação. Se ferramenta nativa não suportar requisito, usar integração com escopos mínimos e testes. Não criar alerta recorrente para negócio encerrado/defasado sem reconciliação.

## 7. Enablement, operação e monitoramento

Playbooks propostos: Discovery (SPICED), Proposal Review (impacto e critérios), Negotiation (decisores, objeções, plano de compra), Win/Loss Review (causas e evidências). Gestor revisa negociações de maior valor e propostas com compra viável, não força data. Revisão semanal: pipeline, aging, slippage, previsão, gap, margem e capacidade. CRO/Finance aprovam limites e prioridade; não culpar vendedores por ranking bruto. PRT estratégica e técnica indicam quatro semanas como estimativa, não prazo contratado.

Dashboard em três níveis: CRO (bookings, target validado, previsão/intervalos, gap, cenário); gestor (coortes, aging, slippage, conversão e filas); vendedor (tarefas, evidências faltantes, risco, próximo passo). BI analítico complementa o CRM para séries históricas e cenários. [Dashboard brief](../business-analysis/dashboard-brief.md).

## 8. Homologação, rollout e rollback

- Inventário prévio de pipelines, propriedades, workflows, integrações, permissões e assinatura. Backup de configuração e amostra de registros.
- Ambiente de teste/sandbox ou grupo controlado, conforme disponibilidade. Testes de contrato, nulos, duplicatas, idempotência, retries, regra de etapa via UI/API/importação, reentrada, ganho/perda, atualização de score e reconciliação de valores.
- Piloto com população/comparação definida antes da execução; medir conversão dentro do trimestre, valor ganho, atividades, capacidade, pipeline futuro e descontos/margem; controlar mix e amostras. Não estimar causalidade por simples antes/depois.
- Aprovação por CRO, Finance, Sales e RevOps. Rollback: desabilitar novas automações, interromper write-back, restaurar configuração e dados autorizados preservando histórico; verificar tarefas e registros.
- Não lançar em produção antes do aceite. Reavaliar restrição e gap periodicamente. A hipótese H2 pode ser refutada e demandar outra solução.

## 9. Decisão econômica

Gap cenário Q2 = 208.140. O cenário +15 p.p. nos 27 deals recentes produz aproximadamente 235.538 adicionais mantendo premissas, não retorno garantido. Revisar primeiro as 9 negociações due, depois as demais elegíveis. Manter aquisição habitual; decisão incremental exige CAC, margem, capacidade e tempo de retorno. Não há custos ou licenças confirmados; nenhuma estimativa de ROI foi declarada.

**Referência:** [LTP completo](README.md), [árvores](trees.json), notebooks 04–07. A arquitetura usa Revenue Architecture/SPICED e RFI como adaptação; detalhes de funcionalidades HubSpot devem ser confirmados nas documentações oficiais e no portal no momento do projeto.
