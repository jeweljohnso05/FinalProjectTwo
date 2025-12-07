
from logic import *

def main()->None:
    """
    method to initialize the main window of the voting app
    and status of the final results window

    """
    application = QApplication([])
    app2 = QApplication([])
    window = Logic()
    window2 = Results()
    window.show()
    application.exec()
    app2.exec()

if __name__ == "__main__":
    main()
