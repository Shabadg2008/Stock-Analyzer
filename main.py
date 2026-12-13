import yfinance as yf
import numpy as np
import matplotlib.pyplot as pl
import pandas as pd

stock = input("Enter Stock Ticker Symbol: \n")
time = input("Enter Time Period (years): \n")

stock_ticker = yf.Ticker(stock)
stock_info = stock_ticker.info
data = yf.download(stock, period = f"{time}y")
close = np.array(data["Close"]).flatten()
open = np.array(data["Open"]).flatten()
ending_price = close[-1]
starting_price = close[0]
total_return = (ending_price - starting_price)/ starting_price * 100
today = close[1:]
previous = close[:-1]
date = data.index
daily_return = (today-previous)/ previous * 100
avg_daily_return = np.mean(daily_return)
standard_deviation = np.std(daily_return)
thirty_average = data["Close"].rolling(window = 30).mean()
ninety_average = data["Close"].rolling(window = 90).mean()
pl.title(f"{stock_info["longName"]}, {time} years")
pl.plot(date, close, label = "Closing Price")
pl.plot(date, thirty_average, label = "30-Day Avg")
pl.plot(date, ninety_average, label = "90-Day Avg")
pl.xlabel('Month')
pl.ylabel("Closing Price ($)")
pl.legend()
pl.grid()
pl.show()
if len(data) <= 90:
    trend = "Not enough Data"
    crossover = "Not enough Data"
else:
    tdy_thirty = thirty_average.iloc[-1, 0]
    tdy_ninety = ninety_average.iloc[-1, 0]
    yesterday_thirty = thirty_average.iloc[-2,0]
    yesterday_ninety = ninety_average.iloc[-2,0]
    if tdy_thirty > tdy_ninety:
        trend = "Bullish"
    elif tdy_thirty < tdy_ninety:
        trend = "Bearish"
    else:
        trend = "Netural"
    if tdy_thirty > tdy_ninety and yesterday_thirty <= yesterday_ninety:
        crossover = "Bullish"
    elif yesterday_thirty >= yesterday_ninety and tdy_ninety > tdy_thirty:
        crossover = "Bearish"
    else:
        crossover = "None"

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
print()
print("Daily Performence")
print()
print(f"Average Daily Return: {avg_daily_return:.3f}%")
print(f"Volatility: {standard_deviation:.3f}%")
print(f"Trend: {trend}")
print(f"Recent Crossover: {crossover}")






