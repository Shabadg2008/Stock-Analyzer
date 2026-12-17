from functions import get_data
from functions import calculate_data
from functions import performance
from functions import display
from functions import plot
import yfinance as yf

stock = input("Enter stock ticker: ").upper()
time = input("Enter number of years: ")

data, sp500 = get_data(stock, time)
stock_info = yf.Ticker(stock).info

metrics = calculate_data(data, sp500)
analysis = performance(metrics)

display(metrics, analysis)
plot(metrics, stock_info, time)