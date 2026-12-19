from PyQt5.QtWidgets import QMainWindow, QWidget, QApplication, QHBoxLayout, QVBoxLayout, QLabel, QPushButton, QTabWidget
from PyQt5.QtCore import Qt, QTimer
import sys

def format_hms(total_seconds: int) -> str:
        hours, rem = divmod(total_seconds, 3600)
        minutes, seconds = divmod(total_seconds, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

class Window(QMainWindow):
    def __init__(self):
        super(Window, self).__init__()

        self.setWindowTitle("Study Timer")
        self.setFixedSize(300, 200)
        self.move(1000,450)
        self.seconds = 0
        self.initUI()

    def initUI(self):
        self.setStyleSheet("""
            QMainWindow {
                background: #1e1e2e;
            }
        """)

        cen_widget = QWidget()
        self.setCentralWidget(cen_widget)
        cen_widget.setStyleSheet("""
            background-color: #181825;
            color: #eff1f5;
        """)

        # ---- MAIN LAYOUT SETUP ----
        # ---------------------------

        main_layout = QVBoxLayout(cen_widget)
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px transparent;
            }
            QTabBar::tab {
                background-color: #313244;
            }
        """)
        main_layout.addWidget(self.tabs)

        # ---- STOPWATCH ----
        # -------------------

        stopwatch_tab = QWidget()
        stopwatch_layout = QVBoxLayout(stopwatch_tab)

        self.text = QLabel("00:00:00")
        self.text.setAlignment(Qt.AlignCenter)
        self.text.setFixedWidth(250)
        self.text.setFixedHeight(100)
        self.text.setStyleSheet("""
            background-color: #1e1e2e;
            max-height: 120px;
            font-family: Jetbrains Mono;
            font-size: 40px;
            font-weight: 700;
            border: 2px solid #313244;
            border-radius: 20px;
        """)
        
        self.tabs.addTab(stopwatch_tab, "Stopwatch")

        buttons = QWidget()
        buttons_layout = QHBoxLayout(buttons)
        buttons.setFixedHeight(40)

        self.tog_button = QPushButton("Start")
        self.tog_button.clicked.connect(self.toggle_timer)
        self.tog_button.setGraphicsEffect(None)
        self.tog_button.setFixedWidth(100)
        self.tog_button.setStyleSheet("""
            QPushButton{  
                padding-right: 9px;
                padding-left: 9px;
                padding-top: 6px;
                padding-bottom: 6px;
                background-color: #313244;
                border-radius: 10px;
            }
            QPushButton::hover{
                background-color: #585b70;
            }
        """)

        self.reset_button = QPushButton("Reset")
        self.reset_button.clicked.connect(self.reset_timer)
        self.reset_button.setGraphicsEffect(None)
        self.reset_button.setFixedWidth(100)
        self.reset_button.setStyleSheet("""
                    QPushButton{  
                        padding-right: 9px;
                        padding-left: 9px;
                        padding-top: 6px;
                        padding-bottom: 6px;
                        background-color: #313244;
                        border-radius: 10px;
                    }
                    QPushButton::hover{
                        background-color: #585b70;
                    }
                """)

        buttons_layout.addWidget(self.tog_button, alignment=Qt.AlignHCenter)
        buttons_layout.addWidget(self.reset_button, alignment=Qt.AlignHCenter)
        stopwatch_layout.addWidget(self.text, alignment=Qt.AlignHCenter)
        stopwatch_layout.addWidget(buttons, alignment=Qt.AlignHCenter)

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.get_time)

        # ---- TIMER ----
        # ---------------

        timer_tab = QWidget()
        timer_layout = QVBoxLayout(timer_tab)
        self.tabs.addTab(timer_tab, "Timer")

    def get_time(self):
        self.seconds += 1
        self.text.setText(format_hms(self.seconds))

    def toggle_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.tog_button.setText("Start")
        else:
            self.timer.start()
            self.tog_button.setText("Pause")

    def reset_timer(self):
        if self.timer.isActive():
            self.timer.stop()
            self.tog_button.setText("Start")
        self.seconds = 0
        self.text.setText("00:00:00")

def window():
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())

window()