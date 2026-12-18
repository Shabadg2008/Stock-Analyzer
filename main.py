from functions import get_data
from functions import calculate_data
from functions import performance
from functions import display
from functions import plot
import yfinance as yf
try:
    stock = input("Enter stock ticker: ").upper()
    time = int(input("Enter number of years: "))
    if time <= 0:
        raise ValueError("Number of years must be positive.")
    data, sp500 = get_data(stock, time)
    stock_info = yf.Ticker(stock).info
    if data.empty or sp500.empty:
        raise ValueError("Historical data not found.")

    metrics = calculate_data(data, sp500)
    analysis = performance(metrics)

    display(metrics, analysis)
    plot(metrics, stock_info, time)
except ValueError as err:
    print(f"Error:{err}")