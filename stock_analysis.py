import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Basic analytics
average_close = df["Close"].mean()
highest_price = df["High"].max()
lowest_price = df["Low"].min()

# Daily returns
df["Daily Return (%)"] = df["Close"].pct_change() * 100
# Risk metrics
volatility = df["Daily Return (%)"].std()
max_drawdown = (df["Close"].min() - df["Close"].max()) / df["Close"].max() * 100

print(f"Volatility (Risk): {volatility:.2f}%")
print(f"Max Drawdown: {max_drawdown:.2f}%")


# Moving average (5-day)
df["MA_5"] = df["Close"].rolling(window=5).mean()

# Trend
trend = "Uptrend" if df["Close"].iloc[-1] > df["Close"].iloc[0] else "Downtrend"

# Print summary
print(" Stock Price Analysis")
print("-----------------------")
print(f"Average Closing Price: {average_close:.2f}")
print(f"Highest Price: {highest_price}")
print(f"Lowest Price: {lowest_price}")
print(f"Overall Trend: {trend}")

# Plot
plt.figure()
plt.plot(df["Date"], df["Close"], label="Close Price")
plt.plot(df["Date"], df["MA_5"], label="5-Day Moving Avg")
plt.xlabel("Date")
plt.ylabel("Price")
plt.title("Stock Price Trend")
plt.legend()
plt.show()
