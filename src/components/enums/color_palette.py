from enum import Enum

from src.components.enums.dwell_state import DwellState
from src.components.enums.popup_type import PopupType


class ColorPalette(Enum):
    GREY = (212, 212, 212)
    YELLOW = (255, 255, 100)
    ORANGE = (255, 210, 120)
    RED = (255, 121, 121)
    LIGHT_GREEN = (150, 255, 150)
    GREEN = (100, 255, 100)

    @property
    def rgb(self) -> str:
        return ', '.join(str(channel) for channel in self.value)


DWELL_COLORS: dict[DwellState, ColorPalette] = {
    DwellState.IDLE: ColorPalette.GREY,
    DwellState.WAITING: ColorPalette.YELLOW,
    DwellState.PENDING: ColorPalette.LIGHT_GREEN,
    DwellState.ALARM: ColorPalette.RED,
    DwellState.FINISHED: ColorPalette.GREEN,
}

POPUP_COLORS: dict[PopupType, ColorPalette] = {
    PopupType.INFO: ColorPalette.GREY,
    PopupType.QUESTION: ColorPalette.YELLOW,
    PopupType.ALARM: ColorPalette.ORANGE,
    PopupType.WARNING: ColorPalette.RED,
    PopupType.SUCCESS: ColorPalette.GREEN,
}