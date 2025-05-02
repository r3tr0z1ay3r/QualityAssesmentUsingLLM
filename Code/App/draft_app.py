from FrontEnd.FrontEnd import EcommerceAnalyzer
from LLM import LLM_Module
import pandas as pd
import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QPushButton, QComboBox, QStackedWidget, 
                             QLabel, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

app = QApplication(sys.argv)
ex = EcommerceAnalyzer()
ex.show()
sys.exit(app.exec_())