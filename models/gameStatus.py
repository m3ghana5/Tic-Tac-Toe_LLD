from enum import Enum, auto

class GameStatus(Enum):
    IN_PROGRESS = auto()
    WIN = auto()
    DRAW = auto()
    PAUSE = auto()
    ENDED = auto()