import sys
sys.path.append('Code/FrontEnd-Package')
sys.path.append('Code/LLM-Package')
sys.path.append('Code/WebScrape')
from FrontEnd import EcommerceAnalyzer
from draft_code import Webscrape
from LLM_Module import run_deepseekLLM_50_batch
import os
import sys
import seaborn as sns
import pandas as pd
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QPushButton, QComboBox, QStackedWidget, 
                             QLabel, QFrame, QMainWindow, QSizePolicy)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont,QPixmap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas



def webscrape(link,website):
    webscrape_obj = Webscrape()
    if website == "Flipkart":
        scrapped_df = webscrape_obj.flipkart_scrape_50(link)



    return scrapped_df

def process_df_llm(dataframe):
    processed_df = run_deepseekLLM_50_batch(dataframe)
    return processed_df
def plot_sentiment_distribution(df: pd.DataFrame):
    """Plot sentiment grouped by quality domain for a product."""
    palette = {"Positive": "green", "Negative": "red", "Neutral": "gray"}
    sns.set(style="whitegrid")
    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot()

    sns.countplot(
        data=df,
        x="Quality_Domain",
        hue="Sentiment",
        palette=palette,
        order=df["Quality_Domain"].value_counts().index,
        ax=ax
    )

    ax.set_title(f"Sentiment by Quality Domain:", fontsize=14)
    ax.set_xlabel("Quality Domain", fontsize=12)
    ax.set_ylabel("Review Count", fontsize=12)
    ax.tick_params(axis='x', rotation=45)
    ax.legend(title="Sentiment")
    plt.tight_layout()
    return fig

def plot_sentiment_distribution_save(df: pd.DataFrame) -> None:
    """Plot sentiment grouped by quality domain for a product."""
    palette = {"Positive": "green", "Negative": "red", "Neutral": "gray"}
    sns.set(style="whitegrid")
    fig, ax = plt.subplots(figsize=(10, 6))

    sns.countplot(
        data=df,
        x="Quality_Domain",
        hue="Sentiment",
        palette=palette,
        order=df["Quality_Domain"].value_counts().index,
        ax=ax
    )

    ax.set_title(f"Sentiment by Quality Domain", fontsize=14)
    ax.set_xlabel("Quality Domain", fontsize=12)
    ax.set_ylabel("Review Count", fontsize=12)
    ax.tick_params(axis='x', rotation=45)
    ax.legend(title="Sentiment")
    plt.tight_layout()
    if os.path.exists("Code/App/temp"):
        plt.savefig("Code/App/temp/tempGraph.png",bbox_inches='tight')
    else:
        os.makedirs("Code/App/temp")
        plt.savefig("Code/App/temp/Temp/tempGraph.png",bbox_inches='tight')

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
        submitButton = QPushButton("Analyze")
        submitButton.clicked.connect(self.onSubmit)
        inputLayout.addWidget(self.linkInput)
        inputLayout.addWidget(submitButton)

        # Dropdown for e-commerce websites
        self.websiteCombo = QComboBox()
        self.websiteCombo.addItems(["Flipkart","Amazon", "eBay", "Etsy", "Walmart", "Shopify"])

        mainLayout.addLayout(inputLayout)
        mainLayout.addWidget(self.websiteCombo)

        # Stacked widget for multiple pages
        self.stackedWidget = QStackedWidget()
        self.stackedWidget.addWidget(self.createWelcomePage())
        self.stackedWidget.addWidget(self.show_graph_window("Code/App/temp/tempGraph.png"))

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
        website = self.websiteCombo.currentText()
        print(f"Selected Website is {website} and the link is {link}")
        raw_data_df = webscrape(link=link,website=website)
        llm_processed_df = process_df_llm(raw_data_df)
        plot_sentiment_distribution_save(llm_processed_df)
        """# Here you would typically process the link and generate graphs
        # For now, we'll just switch to the graph page
        self.stackedWidget.setCurrentIndex(1)
        self.updateGraphNew(plot=graphed_output)"""
        self.stackedWidget.setCurrentIndex(1)
        self.show_graph_window("Code/App/temp/tempGraph.png")

    def show_graph_window(self,graph_filepath, graph_title="Analysis Graph"):
        """
        Display a graph image in a new window from a given filepath.
        
        Parameters:
        -----------
        graph_filepath : str
            Path to the graph image file
        graph_title : str
            Title to display for the window and above the graph
        
        Returns:
        --------
        QMainWindow
            The window that displays the graph
        """
        # Create main window
        window = QWidget()
        window.setWindowTitle(graph_title)
        window.resize(800, 600)
        
        # Create central widget
        central_widget = QWidget()
        window.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Add title label
        title_label = QLabel(graph_title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont('Arial', 14, QFont.Bold))
        layout.addWidget(title_label)
        
        # Create label for the graph image
        graph_label = QLabel()
        graph_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        graph_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(graph_label)
        
        # Check if the file exists
        if os.path.exists(graph_filepath):
            # Load and display the image
            pixmap = QPixmap(graph_filepath)
            
            # Scale pixmap to fit in the container while maintaining aspect ratio
            graph_label.setPixmap(pixmap.scaled(
                graph_label.width(), 
                graph_label.height(),
                Qt.KeepAspectRatio, 
                Qt.SmoothTransformation
            ))
        else:
            # Show error message if file doesn't exist
            graph_label.setText(f"Error: Image file not found at {graph_filepath}")
            graph_label.setStyleSheet("color: red;")
                
        # Add a back button
        backButton = QPushButton("Back to Analysis")
        backButton.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))
        layout.addWidget(backButton)
        window.setLayout(layout)
        
        # Show the window
        return window

    def updateGraph(self, link, website):
        # This is where you would update the graph based on the analysis
        # For now, we'll just display a simple bar graph
        figure = self.stackedWidget.widget(1).layout().itemAt(0).widget().figure
        figure.clear()
        ax = figure.add_subplot(111)
        ax.bar(['Price', 'Rating', 'Reviews'], [100, 4.5, 1000])
        ax.set_title(f"Analysis for {website}")
        figure.canvas.draw()

    def updateGraphNew(self, plot):
        """
        Update the graph display with the provided matplotlib figure.
        
        Parameters:
            plot: A matplotlib figure object containing the visualization to display
        """
        # Get reference to the FigureCanvas widget
        figure_canvas = self.stackedWidget.widget(1).layout().itemAt(0).widget()
        
        # Remove the old figure and replace with the new one
        old_figure = figure_canvas.figure
        figure_canvas.figure = plot
        
        # Update the canvas with the new figure
        figure_canvas.canvas.figure = plot
        plot.set_canvas(figure_canvas.canvas)
        
        # Refresh the display
        figure_canvas.canvas.draw()
        
        # Clean up the old figure to prevent memory leaks
        if old_figure:
            plt.close(old_figure)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = EcommerceAnalyzer()
    ex.show()
    sys.exit(app.exec_())