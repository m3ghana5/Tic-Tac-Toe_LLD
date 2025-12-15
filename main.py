from controllers.gameController import GameController
from models.game import Game
from models.gameStatus import GameStatus
from models.player import Player
from models.bot import Bot
from models.symbol import Symbol
from models.playerType import PlayerType
from models.botDifficultyLevel import BotDifficultyLevel
from strategies.winningstrategies.orderOneColWinningStrategy import OrderOneColWinningStrategy
from strategies.winningstrategies.orderOneRowWinningStrategy import OrderOneRowWinningStrategy
from strategies.winningstrategies.orderOneDiagonalWinningStrategy import OrderOneDiagonalWinningStrategy

class Main:
    # Create a game
    # While game status in progress
    # print board
    # print if undo
    # if yes -> call undo
    # if no -> Move next player
    # check status of game
    # if winner -> print winner
    # else -> print draw
    
    def main(self):
        gameController: GameController = GameController()
        game: Game = gameController.createGame(dimension=3, players= [Player("Meghana", Symbol("X"), PlayerType.HUMAN),
                                               Bot("Abhinav", Symbol("O"), BotDifficultyLevel.EASY)],
                                               winningStrategies=[OrderOneColWinningStrategy(), OrderOneRowWinningStrategy(), OrderOneDiagonalWinningStrategy()])
        print("Game is starting......")
        while gameController.getGameStatus(game) == GameStatus.IN_PROGRESS:
            print("This is how the board looks like:")
            gameController.displayBoard(game)
            if len(game.moves) > 0:
                print("Do anyone want to undo? (y/n)")
                if input().lower() == "y":
                    gameController.undo(game)
                    continue
            gameController.makeMove(game)

        gameController.printResult(game)

if __name__ == '__main__':
    Main().main()