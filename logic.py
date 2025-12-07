from logging import exception
import csv
from resultsgui import *
from PyQt6.QtWidgets import *
from gui import *


class Logic(QMainWindow, Ui_MainWindow):
    """
    class variable to set the constants for the votes of each candidate
    """
    Shallan = 0
    Kaladin = 0
    Jasnah = 0
    Dalinar = 0
    voters = []

    """
    a class to represent the logic for the main voting window
    """

    def __init__(self):
        """
        method that sets the size of the window and sets up the UI from gui.py and resultsgui.py
        :setFixedSize - set dimensions of the logic window
        :setupUi - set up the logic window
        :.ui - creates a variables for the second results window's class to be referenced within Logic
        :submitButton.clicked.connect(lambda:self.submit()) - connects the click of the submitButton to execute the method of submit()
        :resultButton.clicked.connect(lambda:self.result()) - connects the click of the resultButton to execute the method of result()
        """
        super().__init__()
        self.setFixedSize(229, 291)
        self.setupUi(self)
        self.ui = Results()
        self.submitButton.clicked.connect(lambda: self.submit())
        self.resultButton.clicked.connect(lambda: self.result())

    def submit(self)->None:
        """
        method to take in the ID and vote when the submit button is clicked
        and throws exceptions when the wrong input is entered
        """
        try:
            id = int(self.idEntry.text())

            if self.sButton.isChecked():
                self.idCheck(id)
                self.Shallan += 1
                self.file(id, 'Shallan')
            elif self.kButton.isChecked():
                self.idCheck(id)
                self.Kaladin += 1
                self.file(id, 'Kaladin')
            elif self.jButton.isChecked():
                self.idCheck(id)
                self.Jasnah += 1
                self.file(id, 'Jasnah')
            elif self.dButton.isChecked():
                self.idCheck(id)
                self.Dalinar += 1
                self.file(id, 'Dalinar')
            else:
                self.messageLabel.setStyleSheet('red')
                self.messageLabel.setText('Please select a candidate!')

        except IndexError:
            self.messageLabel.setStyleSheet('red')
            self.messageLabel.setText('Enter a 4 digit valid ID')
        except ValueError:
            self.messageLabel.setStyleSheet('red')
            self.messageLabel.setText('Enter a valid ID up to 4 digits')
        except:
            self.messageLabel.setStyleSheet('red')
            self.messageLabel.setText('Already voted!')

    def idCheck(self, number)->None:
        """
        method to check the ID entered by the user and raise exceptions when ID is too short or long
        appends number to the self.voters list if passes, if not then an IndexError is raised
        """
        if len(str(number)) == 4:
            if number not in self.voters:
                self.voters.append(number)
                number = number
            else:
                raise exception(self.messageLabel.setText('Already voted!'))
        else:
            raise IndexError(self.messageLabel.setText('Enter a valid ID up to 4 digits'))

    def file(self, id1, candidate)->None:
        """
        method to save the file with the ID entered by the user + which candidate
        they voted for

        """
        with open('votes.txt', 'a') as f:
            info1 = f'{id1} voted for {candidate}\n'
            f.write(info1)
            self.messageLabel.setStyleSheet('color: green')
            self.messageLabel.setText('Value stored!')
        f.close()

    def result(self)->None:
        """
        method to save the result with the ID entered by the user and displays the result
        -calculates the final result by comparing each candidates' numeric value then
        sets the new text of the results before showing the next window
        """
        self.win = [self.Shallan, self.Kaladin, self.Jasnah, self.Dalinar]
        self.winner = max(self.win)

        if self.win[0] == self.winner:
            self.nameWin = 'Shallan'
        elif self.win[1] == self.winner:
            self.nameWin = 'Kaladin'
        elif self.win[2] == self.winner:
            self.nameWin = 'Jasnah'
        elif self.win[3] == self.winner:
            self.nameWin = 'Dalinar'

        self.hide()
        self.ui.sLabel.setText(f'Shallan:{self.Shallan}')
        self.ui.kLabel.setText(f'Kaladin:{self.Kaladin}')
        self.ui.jLabel.setText(f'Jasnah:{self.Jasnah}')
        self.ui.dLabel.setText(f'Dalinar:{self.Dalinar}')

        self.ui.winnerLabel.setText(f'Winner:{self.nameWin}')

        self.ui.show()


class Results(QWidget, Ui_Form):
    """
    Class to display the results of the voting process
    """
    def __init__(self)->None:
        """
        method to initialise the results window before editing
        is done in the Logic class under the result() method
        """
        super().__init__()
        self.setupUi(self)
        self.hide()
