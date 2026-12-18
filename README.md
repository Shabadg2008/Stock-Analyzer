# Stock Market Analyzer

A Python-based stock market analysis tool that retrieves historical
stock data, calculates financial metrics, identifies market trends,
and compares stock performance against the S&P 500.

## Overview

This project was developed to explore financial data analysis while
strengthening my skills in Python, data processing, statistical
analysis, data visualization, and modular programming.

Users can enter a stock ticker symbol and a historical time period
to receive a detailed analysis of the stock's performance.

## Features

### Financial Analysis
- Average opening and closing prices
- Highest and lowest closing prices
- Starting and ending stock prices
- Total percentage return
- Average daily return
- Daily volatility
- Annualized volatility
- Maximum drawdown

### Technical Analysis
- 30-day moving average
- 90-day moving average
- Bullish, bearish, and neutral trend detection
- Moving average crossover detection

### Benchmark Comparison
- Historical S&P 500 performance
- Stock performance compared against the S&P 500
- Outperformance and underperformance detection

### Data Visualization
- Historical closing price graph
- 30-day and 90-day moving average visualization
- Dynamic company name and time period

## Technologies Used

 Technology | Purpose 

 Python | Core programming language 
 NumPy | Numerical and statistical calculations 
 Pandas | Data processing and moving averages 
 Matplotlib | Data visualization 
 yfinance | Historical financial data retrieval 
 Git and GitHub | Version control 

## Project Structure

```text
Stock-Analyzer/
├── main.py
├── functions.py
├── .gitignore
└── README.md
```

- `main.py` - Handles user input and program execution.
- `functions.py` - Contains data retrieval, financial calculations,
  performance analysis, visualization, and output functions.
- `.gitignore` - Excludes automatically generated Python files.
- `README.md` - Project documentation.

## Installation

Clone the repository:

```bash
git clone https://github.com/Shabadg2008/Stock-Analyzer.git
cd Stock-Analyzer
```

Install the required libraries:

```bash
pip install yfinance numpy pandas matplotlib
```

## Usage

Run the program:

```bash
python main.py
```

Enter a stock ticker and the number of years to analyze.

Example:

Enter stock ticker: AAPL
Enter number of years: 1


The program displays financial metrics and market analysis in
the terminal, followed by a historical stock price graph.

## Skills Demonstrated

- Python programming
- Financial data analysis
- API-based data retrieval
- Data cleaning and preprocessing
- Statistical calculations
- Data visualization
- Modular programming
- Functions and dictionaries
- Git version control

## Future Improvements

- Improved input validation and error handling
- Automated testing
- Multiple stock comparisons
- Interactive financial dashboard
- Additional technical indicators

## Disclaimer

This project is intended for educational purposes only and
should not be used as financial or investment advice.

## Author

Shabad Gill

Computer Science Student | University of Cincinnati

GitHub: https://github.com/Shabadg2008
