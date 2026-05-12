from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field
from typing import Literal
from agents.BaseAgent import BaseAgent
from state.AssistantState import AssistantState
from langchain_core.messages import HumanMessage, SystemMessage


class Route(BaseModel):
    step: Literal['reply', 'tools', 'hitl', 'research'] = Field(
        description='Router between initial subagents'
    )

class RouterAgent(BaseAgent[AssistantState]):
    def __init__(self):
        self.llm = ChatOllama(model='mistral')
        self.llm_router = self.llm.with_structured_output(Route)

    def __call__(self, state: AssistantState):
        decision = self.llm_router.invoke(
            [
                SystemMessage(
                    content="""Route the user input to the correct agent using these rules:
                        - reply: factual questions, definitions, explanations (e.g. 'What is X?', 'Explain Y')
                        - research: comparisons, recommendations, multi-step analysis (e.g. 'Compare X vs Y', 'What is the best...')
                        - tools: requests needing live data or search (e.g. 'Find papers on...', 'Search for...')
                        - hitl: irreversible actions like sending, publishing, or posting (e.g. 'Send this...', 'Email...')
                        """
                ),
                HumanMessage(content=state['user_input'])
            ]
        )
        print(decision)
        return { 'route': decision.step }

    @staticmethod
    def route(state: AssistantState):
        return state['route']