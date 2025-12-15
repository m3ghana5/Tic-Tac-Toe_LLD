from models.cellStatus import CellStatus
from models.player import Player

class Cell:
    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col
        self.cellStatus: CellStatus = CellStatus.EMPTY
        self.player : Player | None = None

    def display(self):
        if self.cellStatus == CellStatus.EMPTY:
            print(" - |", end = "")
        else:
            print(" "+ self.player.symbol.aChar + "|", end = "")