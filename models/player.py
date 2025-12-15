from models.symbol import Symbol
from models.playerType import PlayerType
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # imports for type checking only (avoid runtime circular imports)
    from models.board import Board
    from models.cell import Cell


class Player:
    def __init__(self, name: str, symbol: Symbol, playerType: PlayerType = PlayerType.HUMAN):
        self.symbol = symbol
        self.name = name
        self.playerType: PlayerType = playerType


    def makeMove(self, board: 'Board') -> 'Cell':
        # perform a local import to avoid circular import at module load time
        from models.cell import Cell

        print("Please enter next row")
        row = int(input())
        print("Please enter next column")
        col = int(input())

        return Cell(row, col)