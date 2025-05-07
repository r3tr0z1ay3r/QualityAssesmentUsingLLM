import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QPushButton, QComboBox, QStackedWidget, 
                             QLabel, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

class EcommerceAnalyzer(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Quality Assesment')
        self.setGeometry(100, 100, 800, 600)

        mainLayout = QVBoxLayout()

        # Input section
        inputLayout = QHBoxLayout()
        self.linkInput = QLineEdit()
        self.linkInput.setPlaceholderText("Enter product link here")
        self.productInput = QLineEdit()
        self.productInput.setPlaceholderText("Enter product name here")
        submitButton = QPushButton("Analyze")
        submitButton.clicked.connect(self.onSubmit)
        inputLayout.addWidget(self.linkInput)
        inputLayout.addWidget(self.productInput)
        inputLayout.addWidget(submitButton)

        # Dropdown for e-commerce websites
        self.websiteCombo = QComboBox()
        self.websiteCombo.addItems(["Amazon", "eBay", "Etsy", "Walmart", "Shopify"])

        mainLayout.addLayout(inputLayout)
        mainLayout.addWidget(self.websiteCombo)

        # Stacked widget for multiple pages
        self.stackedWidget = QStackedWidget()
        self.stackedWidget.addWidget(self.createWelcomePage())
        self.stackedWidget.addWidget(self.createGraphPage())

        mainLayout.addWidget(self.stackedWidget)

        self.setLayout(mainLayout)

    def createWelcomePage(self):
        welcomePage = QWidget()
        layout = QVBoxLayout()
        label = QLabel("Welcome to Quality Assesment!")
        label.setAlignment(Qt.AlignCenter)
        label.setFont(QFont("Arial", 20, QFont.Bold))
        layout.addWidget(label)

        instructionLabel = QLabel("Enter a product link and select an e-commerce website to begin analysis.")
        instructionLabel.setAlignment(Qt.AlignCenter)
        layout.addWidget(instructionLabel)

        welcomePage.setLayout(layout)
        return welcomePage

    def createGraphPage(self):
        graphPage = QWidget()
        layout = QVBoxLayout()

        # Placeholder for graphs
        figure = plt.figure(figsize=(5, 4))
        canvas = FigureCanvas(figure)
        layout.addWidget(canvas)

        # Add a back button
        backButton = QPushButton("Back to Analysis")
        backButton.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))
        layout.addWidget(backButton)

        graphPage.setLayout(layout)
        return graphPage

    def onSubmit(self):
        link = self.linkInput.text()
        product_name = self.productInput.text()
        website = self.websiteCombo.currentText()
        print(f"Selected Website is {website} and the link is {link} and the product name is {product_name}")
        
        # Here you would typically process the link and generate graphs
        # For now, we'll just switch to the graph page
        self.stackedWidget.setCurrentIndex(1)
        self.updateGraph(link, website)

    def updateGraph(self, link, website):
        # This is where you would update the graph based on the analysis
        # For now, we'll just display a simple bar graph
        figure = self.stackedWidget.widget(1).layout().itemAt(0).widget().figure
        figure.clear()
        ax = figure.add_subplot(111)
        ax.bar(['Price', 'Rating', 'Reviews'], [100, 4.5, 1000])
        ax.set_title(f"Analysis for {website}")
        figure.canvas.draw()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = EcommerceAnalyzer()
    ex.show()
    sys.exit(app.exec_())