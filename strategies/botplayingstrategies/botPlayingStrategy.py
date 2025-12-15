from models.board import Board
from abc import ABC, abstractmethod

class BotPlayingStrategy(ABC):
    @abstractmethod
    def makeMove(self, bot, board: Board):
        pass
