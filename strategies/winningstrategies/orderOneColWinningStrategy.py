from models.board import Board
from models.cellStatus import CellStatus
from models.move import Move
from strategies.winningstrategies.winningStrategy import WinningStrategy


class OrderOneColWinningStrategy(WinningStrategy):
    def __init__(self):
        self.colCount = {}  # Maps column index to {player_symbol: count}

    def checkWinner(self, board: Board, move: Move) -> bool:
        col = move.cell.col
        player_symbol = move.player.symbol.aChar
        
        if col not in self.colCount:
            self.colCount[col] = {}
        
        if player_symbol not in self.colCount[col]:
            self.colCount[col][player_symbol] = 0
        
        self.colCount[col][player_symbol] += 1
        
        return self.colCount[col][player_symbol] == board.size

    def handleUndo(self, move: Move):
        col = move.cell.col
        player_symbol = move.player.symbol.aChar
        
        if col in self.colCount and player_symbol in self.colCount[col]:
            self.colCount[col][player_symbol] -= 1
            if self.colCount[col][player_symbol] == 0:
                del self.colCount[col][player_symbol]
            if not self.colCount[col]:
                del self.colCount[col]