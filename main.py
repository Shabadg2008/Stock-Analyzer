import yfinance as yf
import pandas as pd
import numpy as np

print("STOCK MARKET ANALZYER")
print()
stock = input("Enter Stock Ticker Symbol: \n")
time = input("Enter Time Period(years): \n")

stock_ticker = yf.Ticker(stock)
data = yf.download(stock, period = f"{time}y")
print(data)
