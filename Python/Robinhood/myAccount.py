import robin_stocks.robinhood as rh
from accountINFO import email, password
# from flask import Flask, jsonify
# from flask_cors import CORS
import json


login = rh.login(email, password, store_session=True)
positions = rh.account.get_open_stock_positions() # Array of dictionaries
portfolio = rh.profiles.load_portfolio_profile() # Array of dictionaries

with open("portfolio.json", "w") as f: 
    json.dump({"portfolio": portfolio, "positions": positions}, f, indent=4)





def get_stocks_in_portfolio():
    stocksPortfolio = []
    for positionDict in positions:
        stocksPortfolio.append(positionDict['symbol'])
    
    print(stocksPortfolio)
    return stocksPortfolio
print(rh.load_user_profile())
rh.logout()