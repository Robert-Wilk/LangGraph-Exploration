from abc import ABC, abstractmethod
from typing import TypeVar, Generic

TState = TypeVar('TState')

class BaseAgent(ABC, Generic[TState]):

    @abstractmethod
    def __init__(self):
        pass

    @abstractmethod
    def __call__(self, state: TState) -> dict:
        pass