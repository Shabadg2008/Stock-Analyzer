import yfinance as yf
import numpy as np

stock = input("Enter Stock Ticker Symbol: \n")
time = input("Enter Time Period(years): \n")

stock_ticker = yf.Ticker(stock)
stock_info = stock_ticker.info
data = yf.download(stock, period = f"{time}y")
close = np.array(data["Close"]).flatten()
open = np.array(data["Open"]).flatten()
ending_price = close[-1]
starting_price = close[0]
total_return = (ending_price - starting_price)/ starting_price * 100

print("STOCK MARKET ANALZYER")
print()
print(f"Company Name: {stock_info["longName"]}")
print(f"Period: {time} Year(s)")
print()
print("Historic Data")
print()
print(f"Average Close: ${np.mean(close):.2f}")
print(f"Average Open: ${np.mean(open):.2f}")
print(f"Lowest Close: ${np.min(close):.2f}")
print(f"Highest Close: ${np.max(close):.2f}")
print(f"Starting Price: ${starting_price:.2f}")
print(f"Ending Price: ${ending_price:.2f}")
print(f"Total Return: {total_return:.2f}%")





