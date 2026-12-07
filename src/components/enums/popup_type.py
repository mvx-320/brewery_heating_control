from enum import Enum, auto


class PopupType(Enum):
    INFO = auto()
    QUESTION = auto()
    ALARM = auto()
    WARNING = auto()
    SUCCESS = auto()
