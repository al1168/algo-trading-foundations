import yfinance as yf

data = yf.download("ALDX", period="2y", interval="1d")

csv_filename = "ALDX_stock_data.csv"


data.to_csv(csv_filename)



