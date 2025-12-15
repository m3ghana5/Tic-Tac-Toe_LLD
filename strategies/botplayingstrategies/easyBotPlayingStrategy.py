from models.board import Board
from models.cellStatus import CellStatus
from strategies.botplayingstrategies.botPlayingStrategy import BotPlayingStrategy


class EasyBotPlayingStrategy(BotPlayingStrategy):

    def makeMove(self, bot, board: Board):
        for row in board.board:
            for cell in row:
                if cell.cellStatus == CellStatus.EMPTY:
                    return cell

        return None