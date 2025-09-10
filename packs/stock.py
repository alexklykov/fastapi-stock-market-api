import yfinance as yf

d = {}

def stock_details(ticker):
    stock = yf.Ticker(ticker)
    s = stock.fast_info
    d.update(
        {
            "open": s['open'],
            "currentPrice": s['lastPrice'],
            "dailyHigh": s['dayHigh'],
            "dailyLow": s['dayLow'],
            "50Price": s['fiftyDayAverage'],
            "200Price": s['twoHundredDayAverage'],
            "currentVolume": s['lastVolume'],
            "10DVol": s['tenDayAverageVolume'],
            "3MVol": s['threeMonthAverageVolume'],
            "shares": s['shares'],
        }
    )
    data = {
        k: (round(v,2) if isinstance(v, float) else v) for k, v in d.items()
    }
    return data
