from models.board import Board
from models.cellStatus import CellStatus
from models.move import Move
from strategies.winningstrategies.winningStrategy import WinningStrategy


class OrderOneDiagonalWinningStrategy(WinningStrategy):
    def __init__(self):
        self.mainDiagCount = {}  # {player_symbol: count} for main diagonal (top-left to bottom-right)
        self.antiDiagCount = {}  # {player_symbol: count} for anti-diagonal (top-right to bottom-left)
        self.boardSize = None

    def checkWinner(self, board: Board, move: Move) -> bool:
        row = move.cell.row
        col = move.cell.col
        player_symbol = move.player.symbol.aChar
        
        if self.boardSize is None:
            self.boardSize = board.size
        
        # Check if move is on a diagonal
        if row != col and (row + col) != board.size - 1:
            return False
        
        # Check main diagonal (top-left to bottom-right)
        if row == col:
            if player_symbol not in self.mainDiagCount:
                self.mainDiagCount[player_symbol] = 0
            self.mainDiagCount[player_symbol] += 1
            if self.mainDiagCount[player_symbol] == board.size:
                return True
        
        # Check anti-diagonal (top-right to bottom-left)
        if row + col == board.size - 1:
            if player_symbol not in self.antiDiagCount:
                self.antiDiagCount[player_symbol] = 0
            self.antiDiagCount[player_symbol] += 1
            if self.antiDiagCount[player_symbol] == board.size:
                return True
        
        return False

    def handleUndo(self, move: Move):
        row = move.cell.row
        col = move.cell.col
        player_symbol = move.player.symbol.aChar
        
        # Handle main diagonal undo
        if row == col:
            if player_symbol in self.mainDiagCount:
                self.mainDiagCount[player_symbol] -= 1
                if self.mainDiagCount[player_symbol] == 0:
                    del self.mainDiagCount[player_symbol]
        
        # Handle anti-diagonal undo
        if self.boardSize and row + col == self.boardSize - 1:
            if player_symbol in self.antiDiagCount:
                self.antiDiagCount[player_symbol] -= 1
                if self.antiDiagCount[player_symbol] == 0:
                    del self.antiDiagCount[player_symbol]