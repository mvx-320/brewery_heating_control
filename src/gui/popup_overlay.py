from typing import Sequence

from PyQt5 import QtCore, QtWidgets, QtGui

from src.components.enums.popup_answer import PopupAnswer
from src.components.enums.popup_type import PopupType
from src.components.enums.color_palette import ColorPalette, POPUP_COLORS

class PopupOverlay(QtWidgets.QWidget):
    answered = QtCore.pyqtSignal(object)
    _open_count = 0

    def __init__(
            self, 
            parent: QtWidgets.QMainWindow, 
            text: str, 
            buttons: Sequence[tuple[PopupAnswer, str]] = ((PopupAnswer.OK, 'OK'),),
            type: PopupType = PopupType.INFO,
    ) -> None: 
        super().__init__(parent)
        self._validate_buttons(buttons)
        self._window: QtWidgets.QMainWindow = parent
        self._answered: bool = False
        color = POPUP_COLORS[type]

        self.setObjectName('overlay')
        self.setAttribute(QtCore.Qt.WA_StyledBackground, True)
        self.setStyleSheet('#overlay { background-color: rgba(0,0,0,150); }')

        box = QtWidgets.QFrame()
        box.setObjectName('box')
        box.setFixedWidth(500)
        box.setStyleSheet(f'*{{background-color: rgb(36,31,49);color: rgb({ColorPalette.GREY.rgb});font-size: 16pt}} #box {{border:5px solid rgb({color.rgb});border-radius: 16px;}}')
        box.setFrameShape(QtWidgets.QFrame.StyledPanel)
        box.setFrameShadow(QtWidgets.QFrame.Raised)
        
        label = QtWidgets.QLabel(text)
        label.setAlignment(QtCore.Qt.AlignCenter)
        label.setWordWrap(True)

        row = QtWidgets.QHBoxLayout()
        # row.addStretch()
        self._buttons = []
        for answer, button_text in buttons:
            btn = QtWidgets.QPushButton(button_text)
            btn.setMinimumHeight(50)
            btn.setMaximumWidth(200)

            # "a=answer" binds the current answer at definition time; without it every
            # button would emit the last answer (late binding in closures).
            # "_" swallows the bool "checked" argument that clicked() passes.
            btn.clicked.connect(lambda _=False, a=answer: self._answer(a))
            row.addWidget(btn)
            self._buttons.append(btn)

        box_layout = QtWidgets.QVBoxLayout(box)
        box_layout.setContentsMargins(24,20,24,20)
        box_layout.setSpacing(24)
        box_layout.addWidget(label)
        box_layout.addLayout(row)

        layout = QtWidgets.QGridLayout(self)
        layout.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(box)

        parent.installEventFilter(self)

    @staticmethod
    def _validate_buttons(buttons: Sequence[tuple[str, str]]) -> None:
        if not buttons:
            raise ValueError('PopupOverlay needs at least one button')
        keys = [key for key, _ in buttons]
        if any(not key for key in keys):
            raise ValueError(f'Button keys must not be empty: {keys}')
        if len(set(keys)) != len(keys):
            raise ValueError(f'Button keys must be unique: {keys}')

    def eventFilter(self, obj: QtCore.QObject, event: QtCore.QEvent) -> bool:
        if obj is self.parent() and event.type() == QtCore.QEvent.Resize:
            self.setGeometry(self.parent().rect())
        return super().eventFilter(obj, event)

    def show(self) -> None:
        PopupOverlay._open_count += 1
        self.parent().centralWidget().setEnabled(False)
        self.setGeometry(self.parent().rect())
        super().show()
        self.raise_()
        self._buttons[0].setFocus()

    def _answer(self, answer: str) -> None:
        if self._answered:
            return
        self._answered = True
        self._window.removeEventFilter(self)
        PopupOverlay._open_count -= 1
        if PopupOverlay._open_count == 0:
            self._window.centralWidget().setEnabled(True)
        self.answered.emit(answer)
        self.deleteLater()
