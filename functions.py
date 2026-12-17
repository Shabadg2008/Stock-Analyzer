import yfinance as yf
import numpy as np
import matplotlib.pyplot as pl
import math
def get_data(stock, time):
    stock_ticker = yf.Ticker(stock)
    stock_info = stock_ticker.info
    data = yf.download(stock, period = f"{time}y").dropna()
    sp500 = yf.download("^GSPC", period = f"{time}y").dropna()
    return data, sp500

def calculate_data(data, sp500):
    close = np.array(data["Close"]).flatten()
    open = np.array(data["Open"]).flatten()
    sp_open = np.array(sp500["Open"]).flatten()
    sp_close = np.array(sp500["Close"]).flatten()
    sp_ending = sp_close[-1]
    sp_starting = sp_close[0]
    ending_price = close[-1]
    starting_price = close[0]
    total_return = round((ending_price - starting_price)/ starting_price * 100, 2)
    today = close[1:]
    previous = close[:-1]
    date = data.index
    daily_return = (today-previous)/ previous * 100
    sp_return = round((sp_ending - sp_starting)/sp_starting * 100, 2)
    avg_daily_return = np.mean(daily_return)
    standard_deviation = np.std(daily_return)
    thirty_average = data["Close"].rolling(window = 30).mean()
    ninety_average = data["Close"].rolling(window = 90).mean()
    annual_volitality = round(standard_deviation * math.sqrt(252), 2)
    total_max = data["Close"].cummax()
    drawdown = (data["Close"] - total_max)/ total_max * 100
    highest_drawdown = drawdown.min()
    max_drawdown = round(highest_drawdown.iloc[0], 2)
    return {
        "close": close,
        "open": open,
        "date": date,
        "starting_price": starting_price,
        "ending_price": ending_price,
        "total_return": total_return,
        "daily_return": daily_return,
        "avg_daily_return": avg_daily_return,
        "standard_deviation": standard_deviation,
        "annual_volatility": annual_volitality,
        "thirty_average": thirty_average,
        "ninety_average": ninety_average,
        "sp_return": sp_return,
        "max_drawdown": max_drawdown
    }
def plot(metrics, stock_info, time):
    date = metrics["date"]
    close = metrics["close"]
    thirty_average = metrics["thirty_average"]
    ninety_average = metrics["ninety_average"]

    pl.title(f"{stock_info['longName']}, {time} years")
    pl.plot(date, close, label="Closing Price")
    pl.plot(date, thirty_average, label="30-Day Avg")
    pl.plot(date, ninety_average, label="90-Day Avg")
    pl.xlabel("Date")
    pl.ylabel("Closing Price ($)")
    pl.legend()
    pl.grid()
    pl.show()
def performance(metrics):
    
    thirty_average = metrics["thirty_average"]
    ninety_average = metrics["ninety_average"]
    total_return = metrics["total_return"]
    sp_return = metrics["sp_return"]
    close = metrics["close"]
    if len(close) <= 90:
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
    if total_return > sp_return:
        Performence = "Ourperformed the S&P 500 during given time frame"
    elif total_return < sp_return:
        Performence = "Underperformed te S&P 500 during given time frame"
    else:
        Performence = "Matched the S&P 500 during the given time frame"
    return {
        "trend": trend,
        "crossover": crossover,
        "performance": performance
    }
def display(metrics, analysis):
    print(f"Average Opening Price: ${np.mean(metrics['open']):.2f}")
    print(f"Average Closing Price: ${np.mean(metrics['close']):.2f}")
    print(f"Highest Closing Price: ${np.max(metrics['close']):.2f}")
    print(f"Lowest Closing Price: ${np.min(metrics['close']):.2f}")
    print(f"Starting Price: ${metrics['starting_price']}")
    print(f"Ending Price: ${metrics['ending_price']}")
    print(f"Total Return: {metrics['total_return']}%")
    print(f"Average Daily Return: {metrics['avg_daily_return']:.2f}%")
    print(f"Daily Volatility: {metrics['standard_deviation']:.2f}%")
    print(f"Annualized Volatility: {metrics['annual_volatility']}%")
    print(f"S&P 500 Return: {metrics['sp_return']}%")
    print(f"Maximum Drawdown: {metrics['max_drawdown']}%")
    print(f"Market Trend: {analysis['trend']}")
    print(f"Crossover: {analysis['crossover']}")
    print(f"Performance: {analysis['performance']}")