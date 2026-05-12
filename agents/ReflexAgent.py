from langchain_ollama import ChatOllama

from agents.BaseAgent import BaseAgent
from state.AssistantState import AssistantState


class ReflexAgent(BaseAgent[AssistantState]):
    def __init__(self):
        self.llm = ChatOllama(model='llama3.2')

    def __call__(self, state: AssistantState):
        response = self.llm.invoke(state['messages'])
        print(response)
        return {
            'messages': [response],
            'final_response': response.content
        }