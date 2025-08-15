import yfinance as yf
import datetime

def fetch_history(symbol, months=12):
    end = datetime.datetime.utcnow().date()
    start = end - datetime.timedelta(days=30*months)
    data = yf.download(symbol, start=start.isoformat(), end=end.isoformat(), progress=False)
    if data is None or data.empty: return None
    return data['Adj Close'] if 'Adj Close' in data.columns else data['Close']

def simulate_long_put(symbol, strike, premium, dte, months=12):
    prices = fetch_history(symbol, months)
    if prices is None: return {'error':'no data'}
    wins=0; t=0; pnls=[]
    for i in range(len(prices)-dte):
        s_entry = float(prices.iloc[i])
        s_exp = float(prices.iloc[i+dte])
        payout = max(0.0, strike - s_exp) - premium
        pnls.append(payout); t+=1
        if payout>0: wins+=1
    return {'winrate': wins/t if t>0 else None, 'avg_pnl': sum(pnls)/t if t>0 else None, 'trades': t}
