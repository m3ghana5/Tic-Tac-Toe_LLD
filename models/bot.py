from models.cell import Cell
from models.player import Player
from models.player import PlayerType
from models.symbol import Symbol
from models.board import Board
from models.botDifficultyLevel import BotDifficultyLevel
from strategies.botplayingstrategies import botPlayingStrategy
from strategies.botplayingstrategies.botPlayingStrategy import BotPlayingStrategy
from strategies.botplayingstrategies.botPlayingStrategyFactory import BotPlayingStrategyFactory


class Bot(Player):
    def __init__(self, name: str, symbol: Symbol, botDifficultyLevel: BotDifficultyLevel = BotDifficultyLevel.EASY):
        super().__init__(name, symbol, PlayerType.BOT)
        self.botDifficultyLevel = botDifficultyLevel
        self.botPlayingStrategy : BotPlayingStrategy = BotPlayingStrategyFactory.getBotPlayingStrategyBasedOnDifficulty(botDifficultyLevel)

    def makeMove(self, board: Board) -> Cell:
        return self.botPlayingStrategy.makeMove(self, board)