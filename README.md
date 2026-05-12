# LangGraph Exploration
This repo is to explore and learn about langGraph's capabilities in the context of creating a research-assistant.
This repo is also used to explore various models from Ollama.

Models used:

| Model       | Sizes Avaliable | Use Case                                 |
|-------------|:---------------:|------------------------------------------|
| llama3.2    |     3B / 8B     | Reflex agent (simple reply)              |
| mistral     |       7B        | Router agent                             |
| deepseek-r1 |     7B–70B      | Planning and execution (reasoning tasks) |

Project structure:
```
research_assistant/
├── main.py                  # entry point, runs the graph
├── graph.py                 # StateGraph assembly, compiled graph
├── streamlit_app.py         # Streamlit UI
├── states/
│   └── AssistantState.py    # default state
├── agents/
│   ├── BaseAgent.py         # base class structure for agents
│   ├── RouterAgent.py       # route between agents based on use-case
│   ├── ReflexAgent.py       # simple reply agent
│   ├── hitlAgent.py         # human-in-the-loop agent (coming soon)
│   ├── researchAgent.py     # multi-step planning + execution (coming soon)
│   └── ToolAgent.py         # tool-using agent introducing ReAct pattern (coming soon)
├── tools/
│   └── search.py            # web search (RAG capabilities)
├── checkpointer.py          # SqliteSaver setup
└── notebooks/
    └── main.ipynb            # debugging
```