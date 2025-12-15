from models.player import Player
from models.cell import Cell

class Move:
    def __init__(self, player: Player, cell: Cell):
        self.player : Player = player
        self.cell : Cell = cell