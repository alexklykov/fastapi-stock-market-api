from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import yfinance as yf
from packs import stock, info
import json

app = FastAPI()

portfolio = []

@app.get('/stock_price_details')
def get_stock_price_details(ticker:str):
    data = stock.stock_details(ticker)
    return data

@app.post('/myPortfolio')
def add_stock_to_portfolio(ticker:str):
    data = stock.stock_details(ticker)
    p = {
            "Ticker": ticker,
            "info": data
        }
    portfolio.append(p)
    return portfolio

@app.get('/balance_sheet')
def get_b_s(ticker:str):
    return info.get_bal_sheet(ticker)

