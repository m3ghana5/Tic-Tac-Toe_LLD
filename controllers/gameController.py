from models.game import Game

# Ideally a singleton
# Abstraction layer so code is loosely coupled
# Game is not sent in constructor so it is not tightly coupled

class GameController:
    def createGame(self, dimension, players, winningStrategies):
        return Game.getBuilder().setDimension(dimension).addPlayers(players).addWinningStrategy(winningStrategies).build()

    def displayBoard(self, game: Game):
        game.printBoard()

    def undo(self, game: Game):
        game.undo()

    def makeMove(self, game: Game):
        game.makeMove(game.board)

    def getGameStatus(self, game: Game):
        return game.gameStatus

    def printResult(self, game: Game):
        return game.printResult()

    def redo(self, game: Game):
        pass

    def redoGame(self, game: Game):
        pass