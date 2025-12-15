from typing import List
from models.cell import Cell
from models.cellStatus import CellStatus


class Board:
    def __init__(self, size : int):
        self.size = size
        self.board : List[List[Cell]] = []

        for i in range(size):
            row = []
            for j in range(size):
                row.append(Cell(i, j))
            self.board.append(row)


    def print(self):
        for row in self.board:
            print("|", end="")
            for cell in row:
                cell.display()
            print()

