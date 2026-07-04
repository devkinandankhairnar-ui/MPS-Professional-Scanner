from abc import ABC, abstractmethod


class BaseIndicator(ABC):

    @abstractmethod
    def calculate(self, df):
        pass