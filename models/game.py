from __future__ import annotations
from typing import List
from models.board import Board
from models.cellStatus import CellStatus
from models.gameStatus import GameStatus
from models.player import Player
from models.move import Move
from models.playerType import PlayerType
from models.cell import Cell
from strategies.winningstrategies.winningStrategy import WinningStrategy


class Game:
    def __init__(self, dimension: int, players: List[Player], winningStrategies: List[WinningStrategy]):
        self.moves : List[Move] = []
        self.board : Board = Board(dimension)
        self.players : List[Player] = players
        self.currMovePlayerIndex : int = 0
        self.gameStatus: GameStatus = GameStatus.IN_PROGRESS
        self.winner : Player | None = None
        self.winningStrategies : List[WinningStrategy] = winningStrategies

    class GameBuilder:
        def __init__(self):
            self.dimension: int | None = None
            self.players : List[Player] = []
            self.winningStrategies: List[WinningStrategy] = []

        def setDimension(self, dimension: int) -> Game.GameBuilder:
            self.dimension = dimension
            return self

        def addPlayers(self, players: List[Player]) -> Game.GameBuilder:
            self.players = players
            return self

        def addWinningStrategy(self, winningStrategies: List[WinningStrategy]) -> Game.GameBuilder:
            self.winningStrategies = winningStrategies
            return self

        def _validate(self):
            if len(self.players) < 2:
                return False
            elif len(self.players) != self.dimension - 1:
                return False

            botCount: int = 0
            for player in self.players:
                if player.playerType == PlayerType.BOT:
                    botCount += 1

            if botCount >= 2:
                return False

            distinctSymbols = set()

            for player in self.players:
                if player.symbol.aChar in distinctSymbols:
                    return False
                distinctSymbols.add(player.symbol.aChar)

            return True


        def build(self) -> Game:
            if self._validate():
                return Game(self.dimension, self.players, self.winningStrategies)
            else:
                raise Exception("Invalid params for game.")

    @staticmethod
    def getBuilder() -> Game.GameBuilder:
        return Game.GameBuilder()

    def printBoard(self):
        self.board.print()

    def printResult(self):
        if self.gameStatus == GameStatus.ENDED:
            print("Game ended")
            print("Winner is " + self.winner.name)
        else:
            print("Game is draw")

    def validateMove(self, cell: Cell) -> bool:
        row = cell.row
        col = cell.col

        if row < 0 or row >= self.board.size or col < 0 or col >= self.board.size:
            return False

        board_cell = self.board.board[row][col]

        return board_cell.cellStatus == CellStatus.EMPTY


    def makeMove(self, board: 'Board'):
        currentPlayer = self.players[self.currMovePlayerIndex]

        proposedCell : Cell = currentPlayer.makeMove(self.board)

        if not self.validateMove(proposedCell):
            return

        cellInBoard = self.board.board[proposedCell.row][proposedCell.col]
        cellInBoard.cellStatus = CellStatus.FILLED
        cellInBoard.player = currentPlayer

        move: Move = Move(currentPlayer, proposedCell)
        self.moves.append(move)

        for winningStrategy in self.winningStrategies:
            if winningStrategy.checkWinner(self.board, move):
                self.gameStatus = GameStatus.ENDED
                self.winner = currentPlayer
                return

        if len(self.moves) == self.board.size ** 2:
            self.gameStatus = GameStatus.DRAW
            return

        self.currMovePlayerIndex += 1
        self.currMovePlayerIndex %= len(self.players)

    def undo(self):
        if len(self.moves) == 0:
            print("No moves to undo")
            return
        
        move = self.moves.pop()
        
        # Reset the cell on the board
        cellInBoard = self.board.board[move.cell.row][move.cell.col]
        cellInBoard.cellStatus = CellStatus.EMPTY
        cellInBoard.player = None
        
        # Call handleUndo on all winning strategies to update their internal maps
        for winningStrategy in self.winningStrategies:
            winningStrategy.handleUndo(move)
        
        # Reset game status
        self.gameStatus = GameStatus.IN_PROGRESS
        self.winner = None
        
        # Move to previous player
        self.currMovePlayerIndex -= 1
        self.currMovePlayerIndex += len(self.players)
        self.currMovePlayerIndex %= len(self.players)



