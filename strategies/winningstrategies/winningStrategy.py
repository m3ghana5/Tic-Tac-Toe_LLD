from abc import ABC, abstractmethod
from models.board import Board
from models.move import Move

class WinningStrategy(ABC):
    @abstractmethod
    def checkWinner(self, board: Board, move: Move) -> bool:
        pass

    @abstractmethod
    def handleUndo(self, move: Move):
        pass