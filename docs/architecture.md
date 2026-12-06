# Arquitetura e padrões do projeto

## Princípio
Separar responsabilidades sem criar abstrações que o case ainda não exige.

## Fluxo de dados
\`\`\`text
Workbook -> Bronze -> Silver -> DuckDB / Gold
                              |
                              v
                    Business Analytics
                              |
                              v
                    Dashboard executivo
\`\`\`

## Responsabilidade por diretório
| Diretório | Responsabilidade | Regra |
|---|---|---|
| data/bronze | Cópias estruturais das fontes | Não editar manualmente |
| data/silver | Dados tratados e flags | Toda regra rastreável |
| data/warehouse | Banco DuckDB local | Gerado, não versionado |
| models/gold | SQL dimensional | Preservar grão e chaves |
| src/revops_analytics | Lógica reutilizável | Funções pequenas e testáveis |
| notebooks | Narrativa e execução | Não duplicar lógica reutilizável |
| scripts | Transformações repetíveis | Execução determinística |
| tests | Contratos e reconciliações | Falhar quando premissas mudam |
| docs | Arquitetura e resultados | Separar fato, hipótese e limitação |

## Padrões
- Bronze preserva a representação recebida.
- Silver aplica transformações justificadas e registra flags.
- Gold organiza dimensões e fatos para consumo.
- Business Analytics consome a camada adequada à pergunta; não é obrigatório usar Gold quando a análise precisa de histórico ainda não modelado.
- Funções ficam em src; notebooks chamam funções e narram evidências; testes verificam contratos.
- Snapshots semanais permitem estimar intervalos, não recuperar timestamps exatos.
- Não somar valores de pipeline ao longo de datas diferentes.
- Episódios abertos são censurados, não perdas.

## Convenção de notebooks
| Ordem | Notebook | Pergunta |
|---|---|---|
| 01 | Data Profiling & Quality | O que existe e quais restrições de qualidade foram encontradas? |
| 02 | DuckDB Modeling | Como registrar Bronze/Silver no warehouse? |
| 03 | Gold Modeling | Como estruturar fatos e dimensões com grão explícito? |
| 04 | Forecast Bridge | O que comprometeu o forecast de Q1? |
| 05 | Funnel Conversion & Stage Aging | Onde o pipeline perde oportunidades e tempo? |

## Convenção de Business Analysis
1. Definir a decisão.
2. Estabelecer métrica operacional e limitações.
3. Identificar a população.
4. Reconciliar o resultado.
5. Localizar sinais de perda, atraso ou baixa previsibilidade.
6. Investigar funil e drivers.
7. Usar Logical Thinking Process quando houver evidências para relações causais.
8. Traduzir achados em recomendações e dashboard.

Ensinar conceitos sob demanda: introduzir somente o conceito necessário para executar ou interpretar o próximo teste.

## Evolução sem overengineering
Não criar camadas, classes ou serviços antes de existir necessidade repetida. O padrão atual é: funções puras, notebooks como narrativa, scripts para transformação e testes para contratos.
