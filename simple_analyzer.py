import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd



# df = pd.read_csv("ALDX_stock_data.csv", header=1)
df = pd.read_csv("ALDX_stock_data.csv", header=0, skiprows=[1, 2])
print(df.dtypes)
df.rename(columns={'Price':'Date'}, inplace=True)
df["Close"] = pd.to_numeric(df['Close'], errors='coerce')
df["Date"] = pd.to_datetime(df['Date'])

df["SMA_50"] = df['Close'].rolling(window=50).mean()
df["SMA_200"] = df['Close'].rolling(window=200).mean()

plt.figure(figsize=(12, 6))
plt.plot(df['Date'], df['Close'], label = 'Price')
plt.plot(df['Date'], df["SMA_50"], label="50-Day SMA", color="orange")
plt.legend()
plt.title("ALDX Price vs Moving Averages")
plt.show()
