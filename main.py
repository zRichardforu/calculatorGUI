from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QWidget,
    QGridLayout, 
    QMessageBox,
    )
from calculations import (onACclick, onCclick, onPercclick, on0click, on1click, on2click, on3click, on4click, on5click, on6click, on7click, on8click, on9click, onAddclick, onCommaclick, onDiffclick, onDivclick, onEqclick, onMultclick)
app = QApplication([])
buttons_layout = ("AC","%", "C", "/",
                  "7", "8", "9", "x",
                  "4", "5", "6", "-",
                  "1", "2", "3", "+",
                  " ", "0", ",", "=")
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.buttons = {} 
        self.setWindowTitle("Calculator")
        layout = QGridLayout()
        main_widget = QWidget()
        self.label = QLabel("")
        layout.addWidget(self.label, 0, 0, 1 ,4)
        for index, text in enumerate(buttons_layout):
            rows = index // 4 + 1
            cols = index % 4
            a = QPushButton(text)
            layout.addWidget(a, rows, cols)
            self.buttons[text] = a
        main_widget.setLayout(layout)
        self.setCentralWidget(main_widget)
        self.on_the_screen = ""
        #Operators
        self.buttons["AC"].clicked.connect(lambda: onACclick(self))
        self.buttons["%"].clicked.connect(lambda: onPercclick(self))
        self.buttons["C"].clicked.connect(lambda: onCclick(self))
        self.buttons["/"].clicked.connect(lambda: onDivclick(self))
        self.buttons["x"].clicked.connect(lambda: onMultclick(self))
        self.buttons["-"].clicked.connect(lambda: onDiffclick(self))
        self.buttons["+"].clicked.connect(lambda: onAddclick(self))
        self.buttons[","].clicked.connect(lambda: onCommaclick(self))
        self.buttons["="].clicked.connect(lambda: onEqclick(self))
        #Numbers
        self.buttons['0'].clicked.connect(lambda: on0click(self))
        self.buttons['1'].clicked.connect(lambda: on1click(self))
        self.buttons['2'].clicked.connect(lambda: on2click(self))
        self.buttons['3'].clicked.connect(lambda: on3click(self))
        self.buttons['4'].clicked.connect(lambda: on4click(self))
        self.buttons['5'].clicked.connect(lambda: on5click(self))
        self.buttons['6'].clicked.connect(lambda: on6click(self))
        self.buttons['7'].clicked.connect(lambda: on7click(self))
        self.buttons['8'].clicked.connect(lambda: on8click(self))
        self.buttons['9'].clicked.connect(lambda:on9click(self))

#layout.setColumnMinimumWidth(col, width) и layout.setRowMinimumHeight(row, height) — минимальная ширина столбца и высота строки.
#layout.setColumnStretch(col, factor) и layout.setRowStretch(row, factor) — пропорции растяжения при увеличении окна (по умолчанию 0 — не растягивается).
        
window = MainWindow()
window.resize(1920, 1080)
window.show()
app.exec()
