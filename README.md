# RevOps Analytics Engineer Case Study

## Apresentações do estudo

[Estudo interativo em português](https://innovatech-cro.vercel.app/caso.html) · [Revisão executiva](https://innovatech-cro.vercel.app/) · [Dossiê técnico](https://innovatech-dossie-tecnico.vercel.app/)

[English presentation](https://innovatech-revenue-case-presentatio.vercel.app/) · [One-page executive summary](https://innovatech-executive-summary-en.vercel.app/)

Projeto de Analytics Engineering e Business Analytics aplicado ao pipeline comercial da Innovatech.

## Objetivo
Investigar por que o forecast de bookings de Q1 ficou 18% abaixo do esperado, construir uma base analítica rastreável e transformar as evidências em uma narrativa executiva e dashboard.

## Estado atual

### Data Engineering
- Bronze: fontes preservadas.
- Data Profiling e Data Quality: executados e documentados.
- Silver: normalização rastreável e flags de qualidade.
- DuckDB: views Bronze/Silver e warehouse reproduzível.
- Gold: fatos e dimensões com granularidade documentada.

Data Engineering está **aprovado com restrições para modelagem e uso analítico**. Isso não certifica a semântica comercial de bookings, forecast, target ou moeda.

### Business Analytics — Q1 e Q2 2025
**BA 01 — Forecast Bridge**
- 22 bookings proxy em Q1 2025: 949.347.
- 85 oportunidades estavam previstas para fechar em Q1 na fotografia de 30/12/2024.
- 66 (77,6%) estavam em Prospecting ou Qualification.
- Apenas 8 dos 22 bookings vieram da coorte inicial.
- 14 bookings vieram de fora da coorte inicial (69,8% do valor realizado).
- Quatro oportunidades Best Case em Negotiation foram marcadas como Closed Lost.
- Sete oportunidades abertas tiveram close_date movida para depois de Q1.

**BA 02 — Funnel Conversion & Stage Aging**
- 650 oportunidades têm histórico, com 8.321 observações.
- 100 das 104 perdas observadas ocorreram em Negotiation.
- Entre 187 saídas observadas de Negotiation, 87 foram ganhos e 100 perdas: win rate de 46,5% entre resolvidas.
- Prospecting tem a maior mediana estimada entre episódios concluídos: 21–34 dias.
- 365 de 445 oportunidades cujo último estágio observado era aberto tinham snapshot com mais de 30 dias de defasagem.
- A variação por segmento é descritiva e não prova causalidade.

A principal concentração de perdas está em Negotiation. Prospecting consome mais tempo entre episódios concluídos. A defasagem dos snapshots impede tratar a distribuição de oportunidades abertas como pipeline atual.

**BA 03 — Q2 Forecast & Action Plan**
- Corte: 31/03/2025; forecast reconstruído sem observações futuras.
- Target hipotético: 1.335.541 (base individual Q1 2024 × 1,15^5).
- 76 negócios previstos para Q2, 4.251.979 de valor bruto, cobertura 3,18x; 77,9% do valor em estágios iniciais.
- Forecast condicional: 1.127.401 (508.533 due + 358.349 outros existentes recentes + 260.518 novos negócios esperados); 84,4% de atingimento e gap 208.140.
- 27 negócios recentes em Proposal/Negotiation, valor 1.570.256. Cenário de +15 p.p. de fechamento no período: incremento 235.538; não é efeito causal validado.
- Prioridade: negociação, motivos de perda, aceleração de propostas e governança; manter aquisição habitual e avaliar investimento incremental após revisão do gap.
- Backtest exploratório expanding-window com três holdouts; sem validação de target oficial ou garantia de desempenho.

Business Analysis documentada com restrições. Na execução 47664970522, os seis notebooks e o warehouse passaram; o push de outputs falhou por concorrência na branch. As hipóteses de causa operacional permanecem abertas. Consulte [notebook 06](notebooks/06_q2_forecast_action_plan.ipynb).

### Logical Thinking Process — diagnóstico e proposta de mudança

- [Documentação completa do LTP](docs/ltp/README.md): linha de raciocínio, evidências, IO Map, CRT, EC, FRT, NBR, PRT estratégica e técnica, EST, CLR e decisões.
- [Blueprint HubSpot](docs/ltp/hubspot-blueprint.md): integração, contrato de propriedades, critérios RFI, Deal Health, workflows, forecast, enablement, piloto e rollback.
- [Notebook 07](notebooks/07_ltp_revenue_architecture.ipynb): dez diagramas reproduzíveis em Python/Matplotlib, a partir de [especificações JSON](docs/ltp/trees.json); os mesmos diagramas estão no Markdown em Mermaid.
- [Handoff do dashboard](docs/business-analysis/dashboard-brief.md): métricas, granularidade, filtros, fontes e critérios de aceite.

Recomendação: recuperar receita próxima ao fechamento e investigar a governança sistêmica antes de ampliar aquisição. H2 é hipótese de causa crítica, não diagnóstico causal comprovado. A implementação HubSpot é proposta, sem alteração de CRM.

## Estrutura
\`\`\`text
data/                 # Bronze, Silver e warehouse local
docs/                 # Arquitetura e evidências de Business Analytics
models/gold/          # SQL do modelo dimensional
notebooks/            # 01 Profiling, 02 DuckDB, 03 Gold, 04 Forecast, 05 Funnel/Aging, 06 Q2 Forecast/Actions, 07 LTP
scripts/              # Transformações repetíveis
src/revops_analytics/ # Lógica Python reutilizável
tests/                # Contratos e reconciliações
\`\`\`

## Como executar
\`\`\`bash
python -m pip install -r requirements.txt
python -m pytest -q
\`\`\`

Execute os notebooks na ordem 01 a 07. O GitHub Actions executa os notebooks, valida testes e salva outputs.

## Próxima etapa
Data Storytelling: consolidar as três respostas, evidências, limitações e ações na narrativa executiva. Validar motivos de perda, atividades, cadência e SLA quando os dados operacionais estiverem disponíveis.

## Limitações
- Valores sem moeda documentada.
- Bookings é proxy: Closed Won + close_date no período + deal_amount.
- Snapshots semanais, não timestamps de eventos.
- Cenário alternativo de target não é meta aprovada.
- Não afirmar causa raiz sem evidência operacional.
