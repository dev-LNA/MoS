import sys
from pathlib import Path
from threading import Thread

from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QPushButton

from src.core import Motor, Config
from src.interface import TCPServer


main_ui_path = Path('assets/mainWindow.ui')

class MotorSimulator(QMainWindow):
    def __init__(self):
        super().__init__()

        

        self.config = Config()                      # Initializes the configuration object
        self.motor = Motor(self.config)                        # Initializes the motor object

        self.tcp_server = TCPServer()

        uic.loadUi(main_ui_path, self)              # Loads the UI from the specified path

        self.btnStart = self.findChild(QPushButton, 'btnStart')
        self.btnStart: QPushButton = self.btnStart    

        self.btnStop = self.findChild(QPushButton, 'btnStop')
        self.btnStop: QPushButton = self.btnStop



        self.btnStart.clicked.connect(self._start_server)        # Starts the TCP server when the start button is clicked
        self.btnStop.clicked.connect(self._stop_server)          # Stops the TCP server when the stop button is clicked

        self.btnStop.setEnabled(False)


        self.tcp_server.signal_running.connect(self.btnStart.setDisabled)
        self.tcp_server.signal_running.connect(self.btnStop.setEnabled)


        print (self.motor.config)                        # Prints the motor configuration to the console




    def _start_server(self):
        print("Starting TCP Server...")
        
        if not self.tcp_server.running:

            self._run_thread = Thread(target=self.tcp_server.run)
            self._run_thread.start()
        else:
            print("Server already running")

    def _stop_server(self):
        if self.tcp_server.running:
            print("Stopping TCP Server...")
            if self._run_thread and self._run_thread.is_alive():
                self.tcp_server.stop_server = True
                self._run_thread.join()
            print("[+] Server stopped")

        else:
            print("Server not running")


        if self.tcp_server.running:
            self._stop_server()


if __name__ == "__main__":
    
    app = QApplication([])            # Instantiates QApplication

    MainWindow = MotorSimulator()
    MainWindow.show()                 # Shows the main window

    sys.exit(app.exec())                        # Executes and waits for end of execution
