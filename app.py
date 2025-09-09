import pandas as pd
import matplotlib.pyplot as plt
trades = pd.read_csv("historical_data.csv")
sent = pd.read_csv("fear_greed_index.csv")
trades.columns = trades.columns.str.strip().str.lower()
sent.columns = sent.columns.str.strip().str.lower()
trades['timestamp ist'] = pd.to_datetime(trades['timestamp ist'], errors='coerce')
sent['date'] = pd.to_datetime(sent['date'], errors='coerce')
trades['date'] = trades['timestamp ist'].dt.date
trades['date'] = pd.to_datetime(trades['date'])
merged = trades.merge(sent[['date','value','classification']], on='date', how='left')
if 'size usd' in merged.columns and 'fee' in merged.columns:
    merged['pnl'] = merged['size usd'] - merged['fee']
else:
    merged['pnl'] = 0
merged['win'] = merged['pnl'] > 0
account_stats = merged.groupby('account').agg({'pnl':'sum','win':'mean','value':'mean','execution price':'mean','size usd':'mean'}).reset_index()
account_stats.to_csv("account_stats.csv", index=False)
daily = merged.groupby('date')['pnl'].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(daily['date'], daily['pnl'])
plt.title("Daily Total PnL")
plt.xlabel("Date")
plt.ylabel("PnL")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("daily_pnl.png")
plt.close()
plt.figure(figsize=(8,5))
merged.boxplot(column='pnl', by='classification')
plt.title("PnL by Market Sentiment")
plt.suptitle("")
plt.xlabel("Sentiment")
plt.ylabel("PnL")
plt.tight_layout()
plt.savefig("pnl_by_sentiment.png")
plt.close()
print("Analysis done. Files saved: account_stats.csv, daily_pnl.png, pnl_by_sentiment.png")