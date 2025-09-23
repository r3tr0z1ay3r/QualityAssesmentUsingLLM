# Quality Assessment Using LLM

## Overview

**Quality Assessment Using LLM** is a Python-based project that leverages web scraping and Large Language Models (LLMs) to assess product quality and sentiment from e-commerce reviews. The system scrapes product reviews from sites like Flipkart, processes them through an LLM to extract sentiment and quality domains, and visualizes insights with an interactive PyQt5-based GUI.

---

## Features

- **Web Scraping:** Collects product reviews (title, content, star rating) from e-commerce sites (e.g., Flipkart) using BeautifulSoup.
- **LLM Integration:** Processes batches of reviews with a Large Language Model (e.g., DeepSeek) to:
  - Identify a representative "quality domain" for each review.
  - Determine review sentiment (positive, negative, neutral).
- **Visualization:** Interactive desktop app (PyQt5) for:
  - Inputting product URLs.
  - Running analysis and viewing sentiment/quality domain distributions via graphs.
- **Batch Processing:** Handles large sets of reviews efficiently by batching and processing in chunks.
- **Word Cloud & Stats:** Generates word clouds and summary statistics from the review data.

---

## Directory Structure

```
Code/
  ├── App/
  │     ├── draft_app.py         
  │     └── app_final_base.py     
  ├── FrontEnd-Package/
  │     ├── FrontEnd.py           
  │     ├── Frontend2.py          
  │     └── Frontend_copilot.py   
  ├── LLM-Package/
  │     ├── LLM_Module.py         
  │     ├── remoteConnectLLM.py   
  │     └── ngrok_OLLAMA_openwebUI_api_testing.ipynb
  └── WebScrape/
        ├── draft_code.py         
        └── Flipkart_WebScrape.ipynb # Scraper notebook
```

---

## Getting Started

### Prerequisites

- Python 3.8+
- PyQt5
- pandas, matplotlib, seaborn, requests, BeautifulSoup4, wordcloud, plotly

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/r3tr0z1ay3r/QualityAssesmentUsingLLM.git
   cd QualityAssesmentUsingLLM
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Create `requirements.txt` if missing. See below for typical dependencies.)*

### Usage

1. **Run the Application:**
   ```bash
   python Code/App/draft_app.py
   ```
   or
   ```bash
   python Code/FrontEnd-Package/Frontend2.py
   ```

2. **Steps:**
   - Enter a product review URL (e.g., a Flipkart product review page).
   - Select the target website.
   - Click "Submit" to scrape reviews, analyze them, and view visualizations.

---

## Example Workflow

- Scrape up to 50 reviews from a Flipkart product.
- Reviews are processed in batches by the LLM:
  - Each review is tagged with a quality domain and sentiment.
- The application displays graphs of sentiment vs. quality domain, and summary word clouds.

---
---

## Project Structure and Code Flow

- **WebScrape/draft_code.py:** Scrapes reviews into DataFrames.
- **LLM-Package/LLM_Module.py:** Processes DataFrames with LLM, adds "Quality_Domain" and "Sentiment" columns.
- **App/draft_app.py or FrontEnd-Package/Frontend2.py:** GUI app to input URLs, trigger scraping & LLM analysis, and show plots.

---

## Customization

- To add more e-commerce sites, extend the `Webscrape` class in `WebScrape/draft_code.py`.
- To use a different LLM, modify `LLM_Module.py` and connection scripts.

---

## License

MIT License

---

## Author

- [r3tr0z1ay3r](https://github.com/r3tr0z1ay3r)

---

## Acknowledgements

- Open-source LLMs (DeepSeek, Ollama, etc.)
- PyQt5, Matplotlib, Seaborn, Plotly, BeautifulSoup, WordCloud
```