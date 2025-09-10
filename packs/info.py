import yfinance as yf
import pandas as pd

def get_bal_sheet(ticker):
    stock = yf.Ticker(ticker)

    df = pd.DataFrame(stock.quarterly_balancesheet)
    
    return df.to_json(orient='records')