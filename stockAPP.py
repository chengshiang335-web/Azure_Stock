import yfinance as yf
import sql_server.db_service as db

#今日行情與指數
def tickerFastInfo(id):
    tick = yf.Ticker(id)
    info = tick.fast_info
    print(f'開盤:{info.open}')
    print(f'今日最高:{info.day_high}')
    print(f'今日最低:{info.day_low}')
    print(f'目前價格:{info.last_price}')
    return info

def tickerInfo(id):
    tick = yf.Ticker(id)
    info = tick.info
    info.keys()
    print(info.keys())
  
    print(f'股票代號:{id}')
    print(f'公司:{ info.get("shortName")}')
    print(f'開盤:{info.get("open")}')
    print(f'今日最高:{info.get("dayHigh")}')
    print(f'今日最低:{info.get("dayLow")}')
    print(f'目前價格:{info.get("currentPrice")}')
    print(f'成交量(股數):{info.get("volume")}')
    return info

def tockHistory(id):
    tick = yf.Ticker(id)
    info = tick.info
    history = tick.history(period="1d")

    company_name = info.get("shortName")
    history['Company'] = company_name
    history['Symbol'] = id
    #history = tick.history(period="1mo")
    print(history.keys())
    print(history)

    # history['ChangePercent'] = history['Close'].pct_change() * 100
    # history['ChangeAmount'] = history['Close'].diff()
    # print(history[['Close','ChangeAmount','ChangePercent']])
   
    # print(history.columns)
    # print(history['Open'])
    # print(history['High'])
    # print(history['Low'])
    # print(history['Close'])
    # print(history['Volume'])
    # print(history['Dividends'])
    # print(history['Stock Splits'])


    return history  

def main():
    stockSymbol = "^GSPC"
    tick = yf.Ticker(stockSymbol)
    info = tick.info
    history = tick.history(period="1d")

    company_name = info.get("shortName")
    history['Company'] = company_name
    history['Symbol'] = stockSymbol    
    
    db.insert_to_db(history)


def get_stock_historyTo_DB():
    tick = yf.Ticker(id)
    history = tick.history(period="5d")
    print(history.keys())
    print(history)

    db.insert_to_db(history)


    return history  


if __name__ == "__main__":
    print("start")
    #tickerInfo("2330.TW")   
    #tockHistory("2330.TW")
    # history =tockHistory("^GSPC")
    
    # db.insert_to_db( history)
    main()

    print("end")    