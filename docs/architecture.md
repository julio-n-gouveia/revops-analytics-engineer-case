# Arquitetura e padrões do projeto

## Princípio

Separar responsabilidades sem criar abstrações que o case ainda não exige.

O projeto segue uma arquitetura em camadas, combinando Medallion para dados e separação entre lógica analítica, execução e comunicação.

## Fluxo de dados

```text
Workbook original
      |
      v
Bronze  ----> preservação e rastreabilidade da fonte
      |
      v
Silver  ----> limpeza aprovada, normalização e flags de qualidade
      |
      v
DuckDB / Gold ----> fatos e dimensões com grãos documentados
      |
      v
Business Analytics ----> métricas, investigações e evidências
      |
      v
Dashboard executivo ----> comunicação e decisão
```

## Responsabilidade por diretório

| Diretório | Responsabilidade | Regra |
|---|---|---|
| data/bronze | Cópias estruturais das fontes | Não editar manualmente |
| data/silver | Dados tratados e flags | Toda regra deve ser rastreável |
| data/warehouse | Banco DuckDB local | Artefato gerado, não versionado |
| models/gold | SQL do modelo dimensional | Preservar contratos de grão e chaves |
| src/revops_analytics | Lógica Python reutilizável | Funções pequenas, explícitas e testáveis |
| notebooks | Narrativa e execução da análise | Não duplicar lógica reutilizável |
| scripts | Processos repetíveis de transformação | Execução determinística |
| tests | Contratos e reconciliações | Falhar quando uma premissa muda |
| docs | Arquitetura, definições e conclusões | Separar fato, hipótese e limitação |

## Padrão de implementação

### 1. Medallion para dados

- Bronze preserva a representação recebida.
- Silver aplica apenas transformações justificadas e registra flags.
- Gold organiza dimensões e fatos para consumo.
- Business Analytics consome a camada mais adequada à pergunta. Não é obrigatório consultar Gold quando uma análise exploratória precisa de um campo ou histórico que ainda não está modelado nela.

### 2. Separação entre lógica e narrativa

- Funções de leitura e cálculo ficam em src/.
- Notebooks chamam as funções, mostram os resultados e explicam a interpretação.
- Scripts executam transformações recorrentes.
- Testes verificam contratos, contagens e reconciliações.
- Documentos registram as conclusões e limitações para quem não precisa ler o código.

### 3. Contratos analíticos

Cada métrica precisa declarar:
- evento contado;
- data usada;
- valor usado;
- unidade de análise;
- população e período;
- fonte;
- limitações conhecidas.

Não chamar um proxy de KPI oficial sem validação do negócio.

### 4. Rastreabilidade temporal

- Para análises históricas, usar o estado conhecido na data de referência.
- Não substituir valor ou etapa históricos pelo estado atual sem declarar essa decisão.
- Snapshots semanais permitem estimar intervalos, não recuperar timestamps exatos de transição.
- Não somar o valor de pipeline ao longo de datas diferentes.

### 5. Testabilidade

- Funções analíticas devem ser determinísticas.
- Testes unitários cobrem comportamento e limites.
- Testes de reconciliação verificam os resultados esperados do case.
- Notebooks devem executar do início ao fim sem depender de variáveis criadas manualmente em sessões anteriores.

## Convenção de notebooks

| Ordem | Notebook | Pergunta |
|---|---|---|
| 01 | Data Profiling & Quality | O que existe nas fontes e quais restrições de qualidade foram encontradas? |
| 02 | DuckDB Modeling | Como registrar e consultar Bronze/Silver no warehouse? |
| 03 | Gold Modeling | Como estruturar fatos e dimensões com grão explícito? |
| 04 | Business Analysis | O que comprometeu o forecast de Q1? |

## Convenção de Business Analysis

A análise começa na pergunta do stakeholder e segue esta ordem:

1. Definir a decisão que a análise deve apoiar.
2. Estabelecer a métrica operacional e suas limitações.
3. Identificar a população que precisa ser explicada.
4. Construir uma reconciliação do resultado.
5. Localizar sinais de perda, atraso, baixa maturidade ou baixa previsibilidade.
6. Investigar o funil e os drivers operacionais.
7. Usar Logical Thinking Process quando houver efeitos indesejáveis e evidências suficientes para conectar relações causais.
8. Traduzir os achados em recomendações e dashboard.

Ensinar conceitos sob demanda: introduzir somente o conceito necessário para executar ou interpretar o próximo teste. Não transformar a investigação em um curso enciclopédico.

## Evolução sem overengineering

Não criar camadas, classes, serviços ou abstrações antes de existir uma necessidade repetida e clara. O padrão atual é intencionalmente pequeno: módulos de funções puras, notebooks como narrativa, scripts para transformação e testes para contratos.
