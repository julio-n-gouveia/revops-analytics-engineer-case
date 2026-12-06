# RevOps Analytics Engineer Case Study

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

### Business Analytics — Q1 2025
**BA 01 — Forecast Bridge**
- 22 bookings proxy em Q1 2025: 949.347.
- 85 oportunidades estavam previstas para fechar em Q1 na fotografia de 30/12/2024.
- 66 (77,6%) estavam em Prospecting ou Qualification.
- Apenas 8 dos 22 bookings vieram da coorte inicial.
- 14 bookings (69,8%) vieram de fora da coorte inicial.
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

## Estrutura
\`\`\`text
data/                 # Bronze, Silver e warehouse local
docs/                 # Arquitetura e evidências de Business Analytics
models/gold/          # SQL do modelo dimensional
notebooks/            # 01 Profiling, 02 DuckDB, 03 Gold, 04 Forecast, 05 Funnel/Aging
scripts/              # Transformações repetíveis
src/revops_analytics/ # Lógica Python reutilizável
tests/                # Contratos e reconciliações
\`\`\`

## Como executar
\`\`\`bash
python -m pip install -r requirements.txt
python -m pytest -q
\`\`\`

Execute os notebooks na ordem 01 a 05. O GitHub Actions executa os notebooks, valida testes e salva outputs.

## Próxima etapa
Investigar motivos de perda em Negotiation e validar dados operacionais de atividade, cadência e SLA. Depois, consolidar a narrativa executiva e construir o dashboard.

## Limitações
- Valores sem moeda documentada.
- Bookings é proxy: Closed Won + close_date no período + deal_amount.
- Snapshots semanais, não timestamps de eventos.
- Cenário alternativo de target não é meta aprovada.
- Não afirmar causa raiz sem evidência operacional.
