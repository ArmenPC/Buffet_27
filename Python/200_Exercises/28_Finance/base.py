#Run "pip install yfinance" in a terminal

import yfinance as yf

stock = yf.Ticker("RBLX")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("RBLX Current Price:", current_price)

stock = yf.Ticker("MCD")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("MCD Current Price:", current_price)

stock = yf.Ticker("BAC")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("BAC Current Price:", current_price)

stock = yf.Ticker("MSFT")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("MSFT Current Price:", current_price)

stock = yf.Ticker("UPS")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("UPS Current Price:", current_price)

stock = yf.Ticker("AAPL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("AAPL Current Price:", current_price)

stock = yf.Ticker("DELL")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("DELL Current Price:", current_price)

stock = yf.Ticker("WMT")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("WMT Current Price:", current_price)

stock = yf.Ticker("MBG.DE")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("MBG.DE Current Price:", current_price)

stock = yf.Ticker("TM")
current_price = stock.history(period="1d")["Close"].iloc[-1]
info = stock.info

print(info["longName"])
print(info["website"])
print("TM Current Price:", current_price)