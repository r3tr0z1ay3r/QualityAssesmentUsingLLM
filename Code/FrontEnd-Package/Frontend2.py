import sys
import json
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QComboBox, QStackedWidget, QLabel,
                             QFrame, QSizePolicy)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


class EcommerceAnalyzer(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('E-Commerce Analyzer')
        self.setGeometry(100, 100, 900, 700)

        mainLayout = QVBoxLayout()

        # Navigation Bar
        navBar = QHBoxLayout()
        navFrame = QFrame()
        navFrame.setStyleSheet("background-color: lightblue; padding: 10px; border-radius: 5px;")
        navFrame.setFixedHeight(50)

        navLayout = QHBoxLayout()
        navLayout.setContentsMargins(10, 5, 10, 5)
        navLayout.setSpacing(10)  # Reduce spacing for better alignment

        homeButton = QPushButton("Home")
        infoButton = QPushButton("Info")

        for btn in [homeButton, infoButton]:
            btn.setStyleSheet(
                "background-color: darkblue; color: white; font-size: 16px; padding: 5px 15px; border-radius: 5px;")
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)  # Buttons expand properly
            navLayout.addWidget(btn)

        navFrame.setLayout(navLayout)
        navBar.addWidget(navFrame)
        mainLayout.addLayout(navBar)

        # Input Section
        inputLayout = QHBoxLayout()
        self.linkInput = QLineEdit()
        self.linkInput.setPlaceholderText("Enter product link here")
        self.linkInput.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)  # Makes input box responsive

        submitButton = QPushButton("Analyze")
        submitButton.setStyleSheet(
            "background-color: green; color: white; font-size: 14px; padding: 5px 15px; border-radius: 5px;")
        submitButton.clicked.connect(self.onSubmit)

        self.websiteCombo = QComboBox()
        self.websiteCombo.addItems(["Flipkart", "Amazon", "eBay", "Etsy", "Walmart", "Shopify"])
        self.websiteCombo.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

        inputLayout.addWidget(self.linkInput, 2)  # Input field takes more space
        inputLayout.addWidget(self.websiteCombo, 1)
        inputLayout.addWidget(submitButton, 1)
        mainLayout.addLayout(inputLayout)

        # Stacked widget for pages
        self.stackedWidget = QStackedWidget()
        self.stackedWidget.addWidget(self.createHomePage())
        self.stackedWidget.addWidget(self.createGraphPage())
        mainLayout.addWidget(self.stackedWidget)

        self.setLayout(mainLayout)

    def createHomePage(self):
        homePage = QWidget()
        layout = QVBoxLayout()
        label = QLabel("Welcome to E-Commerce Quality Assessment!")
        label.setAlignment(Qt.AlignCenter)
        label.setFont(QFont("Arial", 20, QFont.Bold))
        layout.addWidget(label)
        homePage.setLayout(layout)
        return homePage

    def createGraphPage(self):
        graphPage = QWidget()
        layout = QVBoxLayout()

        self.figures = [plt.figure(figsize=(4, 3)) for _ in range(5)]
        self.canvases = [FigureCanvas(fig) for fig in self.figures]

        chartLayout1 = QHBoxLayout()
        chartLayout1.addWidget(self.canvases[0])
        chartLayout1.addWidget(self.canvases[1])

        chartLayout2 = QHBoxLayout()
        chartLayout2.addWidget(self.canvases[2])
        chartLayout2.addWidget(self.canvases[3])

        chartLayout3 = QHBoxLayout()
        chartLayout3.addWidget(self.canvases[4])

        layout.addLayout(chartLayout1)
        layout.addLayout(chartLayout2)
        layout.addLayout(chartLayout3)

        backButton = QPushButton("Back to Home")
        backButton.setStyleSheet(
            "background-color: red; color: white; font-size: 14px; padding: 5px 15px; border-radius: 5px;")
        backButton.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))
        layout.addWidget(backButton)

        graphPage.setLayout(layout)
        return graphPage

    def onSubmit(self):
        link = self.linkInput.text()
        website = self.websiteCombo.currentText()
        self.stackedWidget.setCurrentIndex(1)
        self.updateGraphs(link, website)

    def updateGraphs(self, link, website):
        file_path = "C:/Users/arthi/OneDrive/Documents/project_docx/sample.json"

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            values = data.get(website, {}).get("sales_trend", [10, 20, 30, 40, 50])

            chart_types = ["bar", "line", "scatter", "pie", "hist"]
            for i, (fig, chart) in enumerate(zip(self.figures, chart_types)):
                fig.clear()
                ax = fig.add_subplot(111)
                if chart == "bar":
                    ax.bar(["Jan", "Feb", "Mar", "Apr", "May"], values[:5])
                elif chart == "line":
                    ax.plot(values, marker="o")
                elif chart == "scatter":
                    ax.scatter(range(len(values)), values)
                elif chart == "pie":
                    ax.pie(values[:5], labels=["Jan", "Feb", "Mar", "Apr", "May"])
                elif chart == "hist":
                    ax.hist(values, bins=5)

                ax.set_title(f"{chart.capitalize()} Chart for {website}")
                self.canvases[i].draw()

        except FileNotFoundError:
            print(f"Error: JSON file not found at {file_path}")
        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = EcommerceAnalyzer()
    ex.show()
    app.exec()