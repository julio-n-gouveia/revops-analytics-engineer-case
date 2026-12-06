# Logical Thinking Process — Innovatech

**Status:** desenho lógico e proposta de intervenção, não homologação causal nem implantação. Base: BA01 (Q1 forecast bridge), BA02 (funnel/aging) e BA03 (forecast Q2 e cenários). Corte prospectivo 31/03/2025; Q2 = 01/04–30/06/2025. Escopo: aquisição de oportunidades até bookings, não a totalidade da empresa. CRO como sponsor proposto.

Este documento registra o caminho da investigação e as decisões discutidas. Não substitui o código de cálculo. Os diagramas são gerados a partir de [trees.json](trees.json); o [notebook 07](../../notebooks/07_ltp_revenue_architecture.ipynb) renderiza a mesma estrutura em Python. A cor identifica status, não significância estatística: vermelho = efeito observado/relatado ou risco; âmbar = hipótese/projeção; azul = requisito/injeção; verde = objetivo/efeito desejado/guardrail. Arestas de CRT/FRT são candidatas, não causalidade comprovada. Evidências e hipóteses devem ser lidas separadamente.

## Raciocínio analítico que precedeu o LTP

1. **Qualidade antes do KPI:** preservar Bronze, normalizar datas em Silver, reconciliar fatos/dimensões de Gold. 700 deals; 650 com histórico; 8.321 snapshots semanais; 104 linhas de meta sem elegibilidade oficial. Os 50 negócios sem snapshots foram criados em agosto de 2025, após a cobertura; não pertencem à previsão de Q2. Meta bruta apresenta crescimento em cascata compatível com 1,15 aplicado 13 vezes; não confirmamos a fórmula pretendida.
2. **Q1, diagnóstico:** não forçar o arquivo a reproduzir os 18% relatados. Bookings proxy = 22 ganhos e 949.347 por close_date reportada. Coorte inicial de 30/12/2024: 85 negócios, 4.857.615, 66 early stage (77,6% das oportunidades; 70,9% do valor). 8 ganhos da coorte (286.309); 14 fora dela (663.038; 69,8% do valor). Comparação por estágio com Q2–Q4 de 2024: aproximadamente 10,7 ganhos esperados versus 8. Proposal 1/10 versus 7/23 históricos; Negotiation 4/9 versus 7/13. Quatro Best Case em Negotiation perdidos, 646.220 no corte; não somar ao déficit de conversão, pois há sobreposição. Sete abertos observados com slippage além de Q1. Meta implícita se −18% for válido: aproximadamente 1.157.740; gap 208.393. Contrafactuais no notebook 04 não são recuperações garantidas.
3. **Q2, previsão:** usar somente estado e resultados históricos observáveis até 31/03. Reconstruir o target individual pela hipótese de crescimento de 15% trimestral (base Q1 2024, cinco incrementos); não usar o target original nem 1,5/1,15% mensal. 76 deals previstos e recentes, 4.251.979, cobertura 3,18x e 77,9% do valor early stage. Outros 54 deals recentes com outras datas; não confundir last-known com estado simultâneo. A regra de frescor de sete dias é exploratória. O modelo histórico por estágio e coorte (due/other) estima ganhos observados dentro do trimestre; inclui contribuição média de oportunidades novas, sem criar deals fictícios. Previsão base 1.127.401 (508.533 due + 358.349 other + 260.518 novas), meta cenário 1.335.541, atingimento 84,4%, gap 208.140. Os componentes arredondados podem não somar exatamente. Não é previsão atual de 2026.
4. **Q2, decisão:** 27 negócios recentes em Proposal/Negotiation (16/11; 1.570.256 no total) constituem a fila inicial de revisão, não uma carteira garantida. 9 negociações previstas para Q2 são a primeira prioridade. Negócios other só recebem plano de antecipação se o prazo do comprador permitir. Simular +15 p.p. de probabilidade de ganho dentro do período produz +235.538 sob valores fixos; cerca de +13,3 p.p. cobre o gap. Alternativa exclusivamente via aquisição: aproximadamente +96 oportunidades além da média histórica, sob produtividade constante. Nenhuma comparação de ROI é possível sem custo, margem e capacidade.
5. **Por que H2:** preferimos investigar condições do sistema (governança da progressão e dos riscos) antes de responsabilizar indivíduos (H1, execução comercial). A TOC orienta o desempenho global; não comprova H2. H1, oferta, preço, concorrência, demanda, timing e capacidade seguem como causas concorrentes. Negociação é prioridade econômica, não restrição sistêmica confirmada.

**Separação de medidas:** 46,5% (87 ganhos / 187 saídas resolvidas de Negotiation) refere-se a todo o histórico até 09/06, não à probabilidade de fechar no trimestre. 100/104 perdas observadas ocorreram nessa etapa. Prospecting tem mediana estimada de 21–34 dias entre episódios concluídos; não é tempo de todos os deals. Em 09/06, 365/445 últimos estados abertos estão defasados >30 dias. Essa evidência posterior é diagnóstica, nunca feature de previsão de Q2. A BA03 usa desfecho conservador de primeiro ganho observado no trimestre com close_date dentro dele, distinto do proxy retrospectivo de BA01. Não comparar séries sem explicitar a diferença. Moeda desconhecida.

## Árvores lógicas

### 01 · IO Map — estado desejado

Lógica de necessidade: para atingir o nó superior, os requisitos inferiores precisam estar satisfeitos. Escopo: aquisição até bookings, não lucro corporativo.

```mermaid
flowchart BT
    G["G01 | Bookings crescentes, previsíveis e sustentáveis"]:::goal
    F1["FCS01 | Pipeline suficiente"]:::condition
    F2["FCS02 | Conversão eficiente"]:::condition
    F3["FCS03 | Forecast confiável"]:::condition
    F4["FCS04 | Controle operacional"]:::condition
    N1["Volume, aderência, valor e maturidade compatíveis"]:::condition
    N2["Avanço no prazo, impedimentos tratados, fechamento viável"]:::condition
    N3["Metas validadas, datas realistas, probabilidades calibradas"]:::condition
    N4["Dados tempestivos, capacidade e decisão em tempo hábil"]:::condition
    N1 --> F1
    N2 --> F2
    N3 --> F3
    N4 --> F4
    F1 --> G
    F2 --> G
    F3 --> G
    F4 --> G
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Padrão desejado.** Os quatro fatores são propostas para validar com CRO. A meta trimestral é um indicador do objetivo, não definição de lucro. Retenção, margem e entrega não estão mensuradas; preservação econômica é um guardrail.

### 02 · CRT — realidade atual

Linhas tracejadas são hipóteses, não causalidade demonstrada. UDE05/06 são sinais relacionados, não causas de perdas comprovadas. O gap relatado depende da meta válida.

```mermaid
flowchart BT
    U1["UDE01 | Q1: −18% informado pelo CRO"]:::reported
    Q2["Risco projetado Q2: −15,6% no cenário"]:::scenario
    U2["UDE02 | 66/85 early stage no início de Q1"]:::fact
    U3["UDE03 | Proposal: 1/10 vs 7/23 ganhos históricos"]:::fact
    U4["UDE04 | 4 perdas Best Case em Negotiation: 646.220 no corte"]:::fact
    H3["H03 | Maturidade/prazo insuficientemente validados"]:::hypothesis
    H4["H04 | Impedimentos de compra não resolvidos a tempo"]:::hypothesis
    H5["H05 | Riscos identificados tardiamente"]:::hypothesis
    H2["H02 | Sistema não assegura avanço com evidências de compra (causa crítica candidata)"]:::hypothesis
    U5["UDE05 | 69,8% do valor de Q1 fora da coorte inicial"]:::fact
    U6["UDE06 | 365/445 últimos estados abertos &gt;30 dias em 09/06"]:::fact
    U2 -.-> U1
    U3 -.-> U1
    U4 -.-> U1
    H3 -.-> U2
    H4 -.-> U3
    H4 -.-> U4
    H5 -.-> H4
    H2 -.-> H3
    H2 -.-> H4
    H2 -.-> H5
    U5 -.->|investigar| H2
    U6 -.->|investigar| H2
    U2 -.->|risco recorrente| Q2
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Efeitos e testes.** UDE01 é relato, UDE02–06 são observações com denominadores documentados. H2 candidata: o sistema não assegura que oportunidades avancem e recebam previsão de fechamento com evidências verificáveis do comprador. H03–05 são mecanismos hipotéticos; baixa observabilidade pode ser limitação da extração, não defeito do CRM. Q2 projetado não é UDE realizado. Não inferir contribuição causal somando perdas, maturidade e desvios.

### 03 · EC — conflito candidato

Lógica de necessidade. D e D' só são incompatíveis se disputarem o mesmo recurso limitado. Não se comprovou essa política no cliente.

```mermaid
flowchart BT
    A["A | Atingir bookings de modo sustentável"]:::goal
    B["B | Volume suficiente de oportunidades"]:::condition
    C["C | Aproveitar capacidade e recursos existentes"]:::condition
    D["D | Recursos incrementais para aquisição"]:::hypothesis
    DP["D' | Recursos incrementais para conversão"]:::hypothesis
    I["INJ01 | Manter aquisição habitual; priorizar recuperação e decidir expansão pelo gap residual"]:::injection
    B --> A
    C --> A
    D -.-> B
    DP -.-> C
    D -.->|conflito a validar| DP
    I -->|questiona premissa| D
    I --> DP
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Premissas:** volume suficiente não implica aumento de mídia; melhorar conversão não exige interromper aquisição. A disputa por recursos só é conflito real se houver orçamento/capacidade comum limitado. A injeção proposta preserva a geração habitual e usa gap residual para decidir investimento incremental; testar custo, capacidade e prazo de retorno.

### 04 · FRT — realidade futura

As conexões são prospectivas e condicionadas. Previsão mais confiável apoia decisões, não produz bookings diretamente. E significa condições conjuntas; não garantia.

```mermaid
flowchart BT
    DE1["DE01 | Bookings atingem meta validada"]:::goal
    DE5["DE05/06 | Forecast e estado comercial mais confiáveis"]:::goal
    V["Valor incremental suficiente, sem sacrificar margem"]:::condition
    F["Risco e gap detectados em tempo hábil"]:::condition
    DE2["DE02/03 | Maturidade verificável e avanço eficiente"]:::desired
    DE4["DE04 | Menos perdas evitáveis"]:::desired
    OBS["Estado do comprador e oportunidades observável"]:::desired
    I1["INJ01 | Prioridade por potencial de fechamento"]:::injection
    I2["INJ02 | Avanço por evidência de compra"]:::injection
    I3["INJ03 | Impedimentos conhecidos e tratados"]:::injection
    I4["INJ04 | Forecast calibrado e monitorado"]:::injection
    C["Condições conjuntas: demanda, oferta, capacidade, adesão, prazo viável; aquisição e margem preservadas"]:::condition
    V -.-> DE1
    F -.-> DE5
    DE2 -.-> V
    DE4 -.-> V
    OBS -.-> F
    I1 -.-> DE4
    I2 -.-> DE2
    I3 -.-> DE4
    I3 -.-> OBS
    I4 -.-> F
    C --> I1
    C --> I2
    C --> I3
    C --> I4
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Injeções:** INJ01 prioridade pelo potencial viável; INJ02 avanço por evidência de compra; INJ03 riscos/objeções tratados; INJ04 forecast calibrado e revisto. A gestão do risco precisa resultar em intervenções eficazes e demanda/decisão real do comprador para gerar receita. DE01–06 são estados desejados, não resultados já obtidos. Não extrapolar o cenário +15 p.p. como efeito causal esperado.

### 05 · NBR — ramos negativos e prevenção

Riscos prospectivos; as injeções preventivas integram a solução, não são opcionais.

```mermaid
flowchart BT
    R1["NBR01 | Pipeline futuro enfraquece"]:::risk
    R2["NBR02 | Margem se deteriora"]:::risk
    R3["NBR03 | Capacidade comercial se reduz"]:::risk
    M1["Early stage perde atenção"]:::hypothesis
    M2["Descontos excessivos"]:::hypothesis
    M3["Burocracia de registro"]:::hypothesis
    S1["Prioridade ao fechamento"]:::injection
    S2["Pressão pelo gap"]:::injection
    S3["Regras mais rigorosas"]:::injection
    P1["Preservar aquisição, qualificação e nutrição"]:::guardrail
    P2["Limites de margem e aprovação Finance"]:::guardrail
    P3["Evidência mínima, automação e capacidade monitorada"]:::guardrail
    S1 -.-> M1
    M1 -.-> R1
    S2 -.-> M2
    M2 -.-> R2
    S3 -.-> M3
    M3 -.-> R3
    P1 -.->|previne| M1
    P2 -.->|previne| M2
    P3 -.->|previne| M3
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Cortes preventivos:** manter aquisição e nutrição habitual; aprovar limites de desconto/margem e medir concessões; exigir evidências mínimas e automatizar coleta sem sufocar tempo de venda. Monitorar pipeline futuro, margem e capacidade junto de bookings. Se deteriorarem, revisar/pausar a intervenção.

### 06 · PRT — implantação estratégica

Dependências propostas de necessidade/precedência. Validação de metas, auditoria e recuperação podem começar em paralelo.

```mermaid
flowchart BT
    O["OBJ01 | Governança comercial em operação e recuperação iniciada"]:::goal
    IO6["IO06 | Planos de fechamento elegíveis em execução"]:::condition
    IO7["IO07 | Processo homologado em piloto"]:::condition
    IO8["IO08 | Forecast homologado e rotina semanal"]:::condition
    IO5["IO05 | Capacidade e donos alinhados"]:::condition
    IO4["IO04 | Critérios de avanço aprovados"]:::condition
    IO1["IO01 | Metas validadas"]:::condition
    IO2["IO02 | Pipeline reconciliado"]:::condition
    IO3["IO03 | Motivos de perda e impedimentos investigados"]:::condition
    IO6 --> O
    IO7 --> O
    IO8 --> O
    IO5 --> IO6
    IO5 --> IO7
    IO4 --> IO7
    IO1 --> IO8
    IO2 --> IO6
    IO2 --> IO8
    IO3 --> IO4
    IO2 --> IO4
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Aceite e donos sugeridos:** IO01 CRO/Finance: target e bookings aprovados; IO02 RevOps: estado, dono, valor e prazo reconciliados; IO03 Sales Enablement: razões e evidências documentadas; IO04 RevOps/Sales: critérios RFI aprovados; IO05 gestão: capacidade, papéis e prioridades acordados; IO06 closers/gestão: 27 deals revisados, planos apenas para elegíveis; IO07 RevOps/Sales: piloto sem degradação material de margem/capacidade; IO08 RevOps/CRO: forecast validado e revisão semanal. Começar pela recuperação imediata em paralelo à estruturação. Ver [blueprint](hubspot-blueprint.md) para requisitos técnicos.

### 07 · PRT técnica — HubSpot

Blueprint candidato. Licença e instância real não verificadas; critérios e controles dependem de homologação.

```mermaid
flowchart BT
    O["HubSpot operacional integrado à camada analítica"]:::goal
    T8["IO-T08 | Piloto aprovado, rollback e guardrails"]:::condition
    T5["IO-T05 | Workflows preventivos"]:::condition
    T7["IO-T07 | Playbooks e adoção"]:::condition
    T6["IO-T06 | Forecast e metas reconciliados"]:::condition
    T4["IO-T04 | Deal Health instrumentado"]:::condition
    T3["IO-T03 | Pipeline governado por evidências"]:::condition
    T2["IO-T02 | Propriedades e semântica aprovadas"]:::condition
    T1["IO-T01 | Identidades e fontes reconciliadas"]:::condition
    P["Acesso, licença, sponsor, permissões e segurança"]:::condition
    T8 --> O
    T5 --> T8
    T7 --> T8
    T6 --> T8
    T4 --> T5
    T3 --> T5
    T3 --> T7
    T3 --> T6
    T2 --> T4
    T2 --> T3
    T1 --> T2
    T1 --> T6
    P --> T1
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Pré-requisitos técnicos:** IO-T01 reconciliação de chaves e fontes; IO-T02 contrato de campos; IO-T03 critérios de passagem; IO-T04 risco e freshness; IO-T05 automações com cancelamento/deduplicação; IO-T06 forecast/targets; IO-T07 enablement e adoção; IO-T08 piloto e rollback. [Blueprint técnico](hubspot-blueprint.md).

### 08 · Arquitetura de operação e dados

Fluxo de dados proposto, não dependência causal. Setas representam o sentido de integração. O warehouse do case não é arquitetura de produção homologada.

```mermaid
flowchart BT
    CRM["HubSpot | Deals, owners, atividades, evidências"]:::injection
    ETL["API + n8n/Python | extração incremental, eventos, reconciliação"]:::condition
    SYNC["Write-back idempotente | propriedades analíticas versionadas"]:::condition
    DATA["Bronze → Silver → Gold | DuckDB, SQL, histórico"]:::condition
    MODEL["Python | risco, probabilidade no horizonte, expected bookings"]:::condition
    BI["BI analítico | geração futura, cenários e backtest"]:::desired
    OPS["Dashboards CRM, tarefas, playbooks e forecast nativo"]:::desired
    CRM --> ETL
    ETL --> DATA
    DATA --> MODEL
    MODEL --> SYNC
    SYNC --> CRM
    MODEL --> BI
    CRM --> OPS
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Separação de responsabilidades:** CRM = estado operacional e atividade; warehouse = histórico, cálculo reproduzível e cenários. Integração bidirecional apenas em campos autorizados. Não importar o passado como oportunidades ativas nem confundir forecast nativo com modelo em horizonte fixo.

### 09 · EST — diagnóstico executivo

Condensação da CRT. 69,8% é sinal de composição e previsibilidade, não perda adicional. Q2 é cenário prospectivo separado.

```mermaid
flowchart BT
    U["Q1: −18% relatado pelo CRO"]:::reported
    F["Q2: risco de 15,6% abaixo da meta hipotética"]:::scenario
    A["77,6% early stage no corte de Q1"]:::fact
    B["4 negociações perdidas: 646 mil no corte"]:::fact
    C["69,8% bookings fora da coorte inicial"]:::fact
    H["Governança de maturidade e riscos possivelmente insuficiente (H2)"]:::hypothesis
    A -.-> U
    B -.-> U
    H -.-> A
    H -.-> B
    H -.-> C
    A -.-> F
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Mensagem ao CRO:** o desvio de Q1 é compatível com risco de maturidade, perdas de alto valor e baixa previsibilidade. H2 merece investigação, não acusação à equipe. Evidência: notebooks 04 e 05; Q2 separado: notebook 06.

### 10 · EST — decisão executiva

Condensação da FRT. Recuperação do gap é cenário, não promessa; o forecast apoia a ação. Guardrails preservam desempenho sistêmico.

```mermaid
flowchart BT
    D1["Objetivo: recuperar gap de 208 mil (cenário Q2)"]:::goal
    D2["Gestão comercial mais previsível"]:::goal
    A["Maior conversão no prazo, se intervenções eficazes"]:::desired
    B["Melhor visibilidade de maturidade e riscos"]:::desired
    I1["Priorizar deals maduros e tratar impedimentos"]:::injection
    I2["Avanço por evidências + forecast calibrado"]:::injection
    T["HubSpot + dados: critérios, score, workflows, playbooks, monitoramento"]:::condition
    G["Manter aquisição habitual, proteger margem e capacidade; testar em piloto"]:::guardrail
    A -.-> D1
    B -.-> D2
    I1 -.-> A
    I2 -.-> B
    I2 -.-> A
    T --> I1
    T --> I2
    G --> T
    classDef goal fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef fact fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef reported fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef scenario fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef hypothesis fill:#FEF3C7,stroke:#B45309,color:#172033;
    classDef condition fill:#EFF6FF,stroke:#2563EB,color:#172033;
    classDef injection fill:#DBEAFE,stroke:#1D4ED8,color:#172033;
    classDef desired fill:#DCFCE7,stroke:#15803D,color:#172033;
    classDef risk fill:#FEE2E2,stroke:#B91C1C,color:#172033;
    classDef guardrail fill:#F0FDF4,stroke:#15803D,color:#172033;
```

**Decisão solicitada:** aprovar revisão prioritária dos 27 negócios, auditoria operacional e piloto de governança no CRM, com aquisição habitual preservada. Aprovar expansão incremental somente após revisar o gap, capacidade, custo marginal e prazo. A EST condensa CRT/FRT, mantendo referências e ressalvas para perguntas.

## CLR — auditoria da lógica e critérios de revisão

| Elo | Reserva prioritária | Evidência que falta / teste | Status |
|---|---|---|---|
| H2 → maturidade incompatível | Existência, causalidade, causa adicional | Revisar critérios de etapa, registros de decisão e close dates; comparar com geração tardia e mix | Hipótese |
| H2 → perdas finais | Insuficiência, causa adicional | Auditar negócios ganhos/perdidos por segmento, preço, produto, concorrência, acesso ao decisor e capacidade; buscar casos em que critérios corretos não evitaram perda | Hipótese |
| Defasagem → baixa capacidade de intervir | Inversão causal | Distinguir falha do CRM de lacuna no extrato; verificar atividade e revisão de riscos anterior à perda | Hipótese |
| Injeções → mais ganhos | Efeito previsto, insuficiência | Piloto com coortes comparáveis, ganho observado no horizonte e guardrails; não confundir atualização de probabilidade com venda | Não testado |
| Aumento de aquisição → recuperação | Causa adicional, clareza | Medir ticket, conversão, tempo até fechamento, capacidade, CAC e custo marginal | Não testado |
| Melhora de forecast → mais bookings | Tautologia, causalidade | Forecast só orienta decisões; medir intervenção e fechamento real separadamente | Não é elo direto |

As oito CLR (clareza, existência, causalidade, insuficiência, causa adicional, reversão, efeito previsto, tautologia) devem ser aplicadas na validação conjunta com cliente. Nenhuma causa raiz foi homologada.

## Roadmap e gates

- **S1:** validar metas/booking, revisar dados e negociações prioritárias, abrir auditoria de perdas; preservar geração habitual.
- **S2:** revisar propostas, identificar impedimentos e aprovar critérios RFI, contratos de campos e capacidade.
- **S3:** implementar e testar propriedades, integrações, alertas e playbooks em ambiente autorizado; calibrar forecast.
- **S4:** avaliar piloto, reconciliar métricas, homologar ou corrigir; recalcular gap. Só avaliar aumento incremental de aquisição após medir potencial residual e economia. Não esperar quatro semanas se o prazo de compra exigir revisão antecipada.
- Prazos, donos e plataforma são propostas; não há acesso a portal real nem confirmação de assinatura/capacidade. A TT foi dispensada no escopo executivo: PRT detalhada e backlog bastam para planejar, e ações irreversíveis exigem testes próprios.

## Handoff para Data Storytelling e dashboard

DataPOV preliminar: priorizar receita próxima antes de expandir investimento, com governança sistêmica. A narrativa deve responder às três perguntas do CRO, com um visual principal por pergunta, em vez de apresentar toda a metodologia. EST como apêndice executivo; árvores completas como defesa técnica. Ver [dashboard brief](../business-analysis/dashboard-brief.md). Não iniciar criação do dashboard nesta etapa.

## Referências

- H. William Dettmer, *The Logical Thinking Process: A Systems Approach to Complex Problem Solving*, 2007, cap. 2 (CLR), 3 (IO Map), 4 (CRT), 5 (EC), 6 (FRT/NBR), 7 (PRT/TT), apêndice B (Executive Summary Trees, pp. 343–355).
- Processo LTP aplicado à Fábrica de Receita (V4), referência metodológica da biblioteca do projeto; não evidência do cliente.
- Revenue Architecture, Operating Model/SPICED; Revenue Operations Workbook, critérios RFI; adaptações candidatas para a Innovatech.
- [BA01](../../notebooks/04_business_analysis.ipynb), [BA02](../../notebooks/05_funnel_conversion_stage_aging.ipynb), [BA03](../../notebooks/06_q2_forecast_action_plan.ipynb), [arquitetura](../architecture.md).
