import yfinance as yf
from json import loads,dumps
import pandas as pd
from packs import stock

mu = yf.Ticker("MU")

fi = mu.quarterly_balancesheet

print(fi)