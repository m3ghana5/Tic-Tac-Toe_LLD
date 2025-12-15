from models.board import Board
from models.cellStatus import CellStatus
from models.move import Move
from strategies.winningstrategies.winningStrategy import WinningStrategy


class OrderOneRowWinningStrategy(WinningStrategy):
    def __init__(self):
        self.rowCount = {}  # Maps row index to {player_symbol: count}

    def checkWinner(self, board: Board, move: Move) -> bool:
        row = move.cell.row
        player_symbol = move.player.symbol.aChar
        
        if row not in self.rowCount:
            self.rowCount[row] = {}
        
        if player_symbol not in self.rowCount[row]:
            self.rowCount[row][player_symbol] = 0
        
        self.rowCount[row][player_symbol] += 1
        
        return self.rowCount[row][player_symbol] == board.size

    def handleUndo(self, move: Move):
        row = move.cell.row
        player_symbol = move.player.symbol.aChar
        
        if row in self.rowCount and player_symbol in self.rowCount[row]:
            self.rowCount[row][player_symbol] -= 1
            if self.rowCount[row][player_symbol] == 0:
                del self.rowCount[row][player_symbol]
            if not self.rowCount[row]:
                del self.rowCount[row]