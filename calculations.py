from PyQt5.QtWidgets import QMessageBox
def onACclick(mainwindow):
    mainwindow.label.setText("")
    mainwindow.on_the_screen = ""


def onPercclick(mainwindow):
    try:
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(",", ".")
        mainwindow.on_the_screen = float(mainwindow.on_the_screen) / 100
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(".", ",")
        mainwindow.label.setText(mainwindow.on_the_screen)
    except ValueError:
        mainwindow.label.setText("You cannot use percent of empty line")
        mainwindow.on_the_screen = ""
        return



def onCclick(mainwindow):
    mainwindow.label.setText(mainwindow.on_the_screen[:-1])
    mainwindow.on_the_screen = mainwindow.on_the_screen[:-1]


def onDivclick(mainwindow):
    if (
        (not mainwindow.on_the_screen)
        or mainwindow.on_the_screen[-1] == "/"
        or mainwindow.on_the_screen[-1] == "*"
        or mainwindow.on_the_screen[-1] == "-"
        or mainwindow.on_the_screen[-1] == "+"
        or mainwindow.on_the_screen[-1] == ","
    ):
        QMessageBox.critical(
            mainwindow,
            "Syntax Error",
            "You should not combine operators together or start with an operator.",
        )
    else:
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(",", ".")
        mainwindow.on_the_screen = eval(mainwindow.on_the_screen)
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(".", ",")
        mainwindow.on_the_screen = mainwindow.on_the_screen + "/"
        mainwindow.label.setText(mainwindow.on_the_screen)


def onMultclick(mainwindow):
    if (
        (not mainwindow.on_the_screen)
        or mainwindow.on_the_screen[-1] == "/"
        or mainwindow.on_the_screen[-1] == "*"
        or mainwindow.on_the_screen[-1] == "-"
        or mainwindow.on_the_screen[-1] == "+"
        or mainwindow.on_the_screen[-1] == ","
    ):
        QMessageBox.critical(
            mainwindow,
            "Syntax Error",
            "You should not combine operators together or start with an operator.",
        )
    else:
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(",", ".")
        mainwindow.on_the_screen = eval(mainwindow.on_the_screen)
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(".", ",")
        mainwindow.on_the_screen = mainwindow.on_the_screen + "*"
        mainwindow.label.setText(mainwindow.on_the_screen)


def onDiffclick(mainwindow):
    if (
        (not mainwindow.on_the_screen)
        or mainwindow.on_the_screen[-1] == "/"
        or mainwindow.on_the_screen[-1] == "*"
        or mainwindow.on_the_screen[-1] == "-"
        or mainwindow.on_the_screen[-1] == "+"
        or mainwindow.on_the_screen[-1] == ","
    ):
        QMessageBox.critical(
            mainwindow,
            "Syntax Error",
            "You should not combine operators together or start with an operator.",
        )
    else:
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(",", ".")
        mainwindow.on_the_screen = eval(mainwindow.on_the_screen)
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(".", ",")
        mainwindow.on_the_screen = mainwindow.on_the_screen + "-"
        mainwindow.label.setText(mainwindow.on_the_screen)


def onAddclick(mainwindow):
    if (
        (not mainwindow.on_the_screen)
        or mainwindow.on_the_screen[-1] == "/"
        or mainwindow.on_the_screen[-1] == "*"
        or mainwindow.on_the_screen[-1] == "-"
        or mainwindow.on_the_screen[-1] == "+"
        or mainwindow.on_the_screen[-1] == ","
    ):
        QMessageBox.critical(
            mainwindow,
            "Syntax Error",
            "You should not combine operators together or start with an operator.",
        )
    else:
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(",", ".")
        mainwindow.on_the_screen = eval(mainwindow.on_the_screen)
        mainwindow.on_the_screen = str(mainwindow.on_the_screen).replace(".", ",")
        mainwindow.on_the_screen = mainwindow.on_the_screen + "+"
        mainwindow.label.setText(mainwindow.on_the_screen)


def onCommaclick(mainwindow):
    if (
        (not mainwindow.on_the_screen)
        or mainwindow.on_the_screen[-1] == "/"
        or mainwindow.on_the_screen[-1] == "*"
        or mainwindow.on_the_screen[-1] == "-"
        or mainwindow.on_the_screen[-1] == "+"
        or mainwindow.on_the_screen[-1] == ","
    ):
        QMessageBox.critical(
            mainwindow,
            "Syntax Error",
            "You should not combine operators together or start with an operator.",
        )
    else:
        mainwindow.on_the_screen = str(eval(mainwindow.on_the_screen))
        mainwindow.on_the_screen.replace(".",",")
        mainwindow.on_the_screen = str(mainwindow.on_the_screen) + ","
        mainwindow.label.setText(mainwindow.on_the_screen)
        mainwindow.on_the_screen.replace(",",".")


def onEqclick(mainwindow):
    try:
        mainwindow.on_the_screen = mainwindow.on_the_screen.replace(",", ".")
        mainwindow.on_the_screen = str(eval(mainwindow.on_the_screen))
        mainwindow.on_the_screen.replace(".",",")
        mainwindow.label.setText(mainwindow.on_the_screen)
        mainwindow.on_the_screen = str(eval(mainwindow.on_the_screen))
        mainwindow.on_the_screen = mainwindow.on_the_screen.replace(",", ".")

    except ZeroDivisionError:
        mainwindow.label.setText("Division by zero")
        mainwindow.on_the_screen = ""
    except SyntaxError:
        mainwindow.label.setText("Syntax Error")
        mainwindow.on_the_screen = ""


def on0click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "0")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "0"
    mainwindow.on_the_screen.replace(",",".")


def on1click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "1")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "1"
    mainwindow.on_the_screen.replace(",",".")


def on2click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "2")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "2"
    mainwindow.on_the_screen.replace(",",".")


def on3click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "3")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "3"
    mainwindow.on_the_screen.replace(",",".")


def on4click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "4")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "4"
    mainwindow.on_the_screen.replace(",",".")


def on5click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "5")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "5"
    mainwindow.on_the_screen.replace(",",".")



def on6click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "6")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "6"
    mainwindow.on_the_screen.replace(",",".")



def on7click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "7")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "7"
    mainwindow.on_the_screen.replace(",",".")



def on8click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "8")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "8"
    mainwindow.on_the_screen.replace(",",".")



def on9click(mainwindow):
    mainwindow.on_the_screen.replace(".",",")
    mainwindow.label.setText(mainwindow.on_the_screen + "9")
    mainwindow.on_the_screen = mainwindow.on_the_screen + "9"
    mainwindow.on_the_screen.replace(",",".")

