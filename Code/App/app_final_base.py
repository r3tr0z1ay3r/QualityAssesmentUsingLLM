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
                             QLabel, QFrame, QMainWindow, QSizePolicy, QProgressBar)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


class WorkerThread(QThread):
    finished = pyqtSignal(pd.DataFrame)
    progress = pyqtSignal(int)
    
    def __init__(self, link, website,product_name):
        super().__init__()
        self.link = link
        self.website = website
        self.productName = product_name
    def run(self):
        # Update progress to 10%
        self.progress.emit(10)
        
        # Run webscrape
        webscrape_obj = Webscrape()
        if self.website == "Flipkart":
            scrapped_df = webscrape_obj.flipkart_scrape_50(self.link)
        else:
            # Handle other websites if needed
            scrapped_df = pd.DataFrame()  # Empty dataframe as placeholder
        
        # Update progress to 50%
        self.progress.emit(50)
        
        # Process with LLM
        processed_df = run_deepseekLLM_50_batch(scrapped_df)
        
        # Update progress to 90%
        self.progress.emit(90)
        
        # Create the graph
        plot_sentiment_distribution_save(processed_df,product_name=self.productName)
        
        # Update progress to 100%
        self.progress.emit(100)
        
        # Signal completion with the processed dataframe
        self.finished.emit(processed_df)


def webscrape(link, website):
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


def plot_sentiment_distribution_save(df: pd.DataFrame,product_name) -> None:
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
    for i, p in enumerate(ax.patches):
    # Get the height of each bar
        height = p.get_height()
        if height > 0:  # Only add label if the bar has height
            # Add the text label
            ax.text(
                p.get_x() + p.get_width()/2.,  # x-coordinate (center of the bar)
                height + 0.1,                   # y-coordinate (slightly above the bar)
                str(int(height)),               # text (count as integer)
                ha="center",                    # horizontal alignment
                va="bottom",                    # vertical alignment
                fontweight='bold',              # make it bold
                fontsize=9                      # font size
            )
    ax.set_title(f"Sentiment by Quality Domain", fontsize=14)
    ax.set_xlabel("Quality Domain", fontsize=12)
    ax.set_ylabel("Review Count", fontsize=12)
    ax.tick_params(axis='x', rotation=45)
    ax.legend(title="Sentiment")
    plt.tight_layout()
    if os.path.exists("Code/App/temp"):
        plt.savefig("Code/App/temp/tempGraph.png", bbox_inches='tight')
    else:
        os.makedirs("Code/App/temp")
        plt.savefig("Code/App/temp/tempGraph.png", bbox_inches='tight')


class LoadingScreen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUI()
    
    def setupUI(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        
        # Loading message
        self.label = QLabel("Processing data, please wait...")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont("Arial", 12))
        
        # Progress bar
        self.progress_bar = QProgressBar(self)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setFixedWidth(300)
        
        # Task label
        self.task_label = QLabel("Initializing...")
        self.task_label.setAlignment(Qt.AlignCenter)
        
        layout.addWidget(self.label)
        layout.addWidget(self.progress_bar, 0, Qt.AlignCenter)
        layout.addWidget(self.task_label)
    
    def update_progress(self, value):
        self.progress_bar.setValue(value)
        
        # Update task message based on progress value
        if value <= 10:
            self.task_label.setText("Initializing webscraping...")
        elif value <= 50:
            self.task_label.setText("Processing data with LLM...")
        elif value <= 90:
            self.task_label.setText("Generating visualization...")
        else:
            self.task_label.setText("Finalizing...")


class EcommerceAnalyzer(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Quality Assessment')
        self.setGeometry(100, 100, 800, 600)

        mainLayout = QVBoxLayout()
        
        # Input section
        inputLayout = QHBoxLayout()
        self.linkInput = QLineEdit()
        self.linkInput.setPlaceholderText("Enter product link here")
        self.productInput = QLineEdit()
        self.productInput.setPlaceholderText("Enter Product Name here")
        submitButton = QPushButton("Analyze")
        submitButton.clicked.connect(self.onSubmit)
        inputLayout.addWidget(self.linkInput)
        inputLayout.addWidget(self.productInput)
        inputLayout.addWidget(submitButton)

        # Dropdown for e-commerce websites
        self.websiteCombo = QComboBox()
        self.websiteCombo.addItems(["Flipkart", "Amazon", "eBay", "Etsy", "Walmart", "Shopify"])

        mainLayout.addLayout(inputLayout)
        mainLayout.addWidget(self.websiteCombo)

        # Stacked widget for multiple pages
        self.stackedWidget = QStackedWidget()
        self.stackedWidget.addWidget(self.createWelcomePage())
        
        # Create and add loading screen
        self.loadingScreen = LoadingScreen()
        self.stackedWidget.addWidget(self.loadingScreen)
        
        # Add placeholder for graph window - will be replaced in runtime
        graphPlaceholder = QWidget()
        self.stackedWidget.addWidget(graphPlaceholder)

        mainLayout.addWidget(self.stackedWidget)

        self.setLayout(mainLayout)

    def createWelcomePage(self):
        welcomePage = QWidget()
        layout = QVBoxLayout()
        label = QLabel("Welcome to Quality Assessment!")
        label.setAlignment(Qt.AlignCenter)
        label.setFont(QFont("Arial", 20, QFont.Bold))
        layout.addWidget(label)

        instructionLabel = QLabel("Enter a product link and select an e-commerce website to begin analysis.")
        instructionLabel.setAlignment(Qt.AlignCenter)
        layout.addWidget(instructionLabel)

        welcomePage.setLayout(layout)
        return welcomePage

    def onSubmit(self):
        link = self.linkInput.text()
        website = self.websiteCombo.currentText()
        product_name = self.productInput.text()
        print(f"Selected Website is {website} and the link is {link}")
        
        # Show loading screen
        self.stackedWidget.setCurrentIndex(1)
        
        # Create worker thread
        self.worker = WorkerThread(link, website,product_name)
        self.worker.progress.connect(self.loadingScreen.update_progress)
        self.worker.finished.connect(self.processingDone)
        
        # Start processing in background
        self.worker.start()
    
    def processingDone(self, processed_df):
        # Replace the graph widget with new graph window
        if self.stackedWidget.count() > 2:
            old_widget = self.stackedWidget.widget(2)
            self.stackedWidget.removeWidget(old_widget)
            old_widget.deleteLater()
        
        graph_window = self.show_graph_window("Code/App/temp/tempGraph.png", f"Sentiment Analysis of {self.productInput.text()}")
        self.stackedWidget.addWidget(graph_window)
        
        # Switch to graph view
        self.stackedWidget.setCurrentIndex(2)

    def show_graph_window(self, graph_filepath, graph_title="Graph"):
        """
        Create a widget to display a graph image from a given filepath.
        
        Parameters:
        -----------
        graph_filepath : str
            Path to the graph image file
        graph_title : str
            Title to display above the graph
        
        Returns:
        --------
        QWidget
            The widget that displays the graph
        """
        # Create widget
        graph_widget = QWidget()
        layout = QVBoxLayout(graph_widget)
        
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
                700, 
                500,
                Qt.KeepAspectRatio, 
                Qt.SmoothTransformation
            ))
        else:
            # Show error message if file doesn't exist
            graph_label.setText(f"Error: Image file not found at {graph_filepath}")
            graph_label.setStyleSheet("color: red;")
        
        # Add back button
        back_button = QPushButton("Back to Home")
        back_button.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))
        layout.addWidget(back_button, 0, Qt.AlignCenter)
        
        return graph_widget


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = EcommerceAnalyzer()
    ex.show()
    sys.exit(app.exec_())