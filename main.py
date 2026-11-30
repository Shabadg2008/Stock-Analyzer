import yfinance as yf
import numpy as np

stock = input("Enter Stock Ticker Symbol: \n")
time = input("Enter Time Period(years): \n")

stock_ticker = yf.Ticker(stock)
stock_info = stock_ticker.info
data = yf.download(stock, period = f"{time}y")
close = np.array(data["Close"])
closemean = round(np.mean(close), 2)
open = np.array(data["Open"])
openmean = round(np.mean(open), 2)

print("STOCK MARKET ANALZYER")
print()
print(f"Company Name: {stock_info["longName"]}")
print(f"Period: {time} Year(s)")
print()
print("Historic Data")
print()
print(f"Average Close: ${closemean}")
print(f"Average Open: ${openmean}")




