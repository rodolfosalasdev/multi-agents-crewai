# Multi Agents — CrewAI

Pipeline **multi-agente** de referência usando **CrewAI** com três papéis especializados: pesquisador, redator e revisor.

Este repositório demonstra quando **um único agente não basta** — tarefas complexas se beneficiam de divisão de responsabilidades, contexto encadeado e revisão dedicada.

## O que este projeto faz

- Define 3 agentes com roles distintos:
  - **Market Research Analyst** — coleta insights factuais
  - **Technical Content Strategist** — transforma pesquisa em executive brief
  - **Editorial Reviewer** — revisa clareza e estrutura
- Encadeia 3 tasks sequenciais com `context` entre elas
- Executa o crew com `Process.sequential`
- CLI: `multi-agents research "tópico"`

## Por que CrewAI?

| Critério | CrewAI |
|---|---|
| Multi-agente | Roles, goals e backstory first-class |
| Orquestração | Tasks com dependências explícitas via `context` |
| Produtividade | Menos boilerplate que montar grafos manualmente |
| Estudo | Padrão popular para equipes de agentes especializados |

Comparamos com LangGraph no repo [ai-agent-llm-tools-rag](https://github.com/rodolfosalasdev/ai-agent-llm-tools-rag):

- **LangGraph** → controle fino de estado e loops (agente único ReAct + tools)
- **CrewAI** → coordenação de papéis humanos-like (pesquisa → redação → revisão)

## Arquitetura

```text
Topic
  │
  ▼
Research Task ──► Researcher Agent
  │
  ▼
Writing Task ──► Writer Agent
  │
  ▼
Review Task ──► Reviewer Agent
  │
  ▼
Final Executive Brief
```

## Pré-requisitos

- Python 3.11+
- Chave OpenAI (`OPENAI_API_KEY`)

## Como rodar

```bash
git clone https://github.com/rodolfosalasdev/multi-agents-crewai.git
cd multi-agents-crewai
git checkout develop

python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

cp .env.example .env
# Edite .env com sua OPENAI_API_KEY
```

### Exemplo

```bash
multi-agents research "Tendências de agentes de IA em suporte ao cliente em 2026"
```

Saída esperada: executive brief em Markdown (~400 palavras), revisado pelo agente editor.

## Testes

```bash
pytest
```

Os testes mockam `Crew.kickoff` — não consomem créditos OpenAI.

## Estrutura

```text
src/multi_agents/
  agents/roles.py              # definição dos agentes
  tasks/research_pipeline.py   # tasks encadeadas
  crew.py                      # composição do Crew
  cli.py                       # Typer CLI
tests/
```

## Quando usar multi-agente vs agente único

| Cenário | Recomendação |
|---|---|
| FAQ + RAG + 1-2 tools | Agente único (LangGraph) |
| Relatório com pesquisa + redação + QA | Multi-agente (CrewAI) |
| API de produto | NestJS ([agent-service](https://github.com/rodolfosalasdev/agent-service)) |

## Próximos passos

- Expor pipeline via API
- Persistir outputs e métricas por run
- Orquestrar tudo via frontend unificado

## Repositórios relacionados

- [agent-service](https://github.com/rodolfosalasdev/agent-service)
- [ai-agent-llm-tools-rag](https://github.com/rodolfosalasdev/ai-agent-llm-tools-rag)

## Licença

MIT
