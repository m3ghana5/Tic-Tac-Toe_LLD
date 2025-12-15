from models.botDifficultyLevel import BotDifficultyLevel
from strategies.botplayingstrategies.easyBotPlayingStrategy import EasyBotPlayingStrategy
from strategies.botplayingstrategies.hardBotPlayingStrategy import HardBotPlayingStrategy
from strategies.botplayingstrategies.mediumBotPlayingStrategy import MediumBotPlayingStrategy


class BotPlayingStrategyFactory:
    @staticmethod
    def getBotPlayingStrategyBasedOnDifficulty(difficulty: BotDifficultyLevel):
        if difficulty == BotDifficultyLevel.EASY:
            return EasyBotPlayingStrategy()
        elif difficulty == BotDifficultyLevel.MEDIUM:
            return MediumBotPlayingStrategy()
        elif difficulty == BotDifficultyLevel.HARD:
            return HardBotPlayingStrategy()
        return EasyBotPlayingStrategy()
