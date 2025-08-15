from .analytics_pop import pop_long_put
from .sentiment_engine import SentimentEngine
from .data_scraper import fetch_rss
SENT = SentimentEngine()

def liquidity_score(oi, bid, ask):
    if oi is None: oi=0
    spread = (ask-bid) if (ask and bid) else 9999
    return max(0.0, min(1.0, (oi/(oi+1000)) * (1.0 if spread<0.5 else 0.5)))

def suggest_for_ticker(symbol, option_chain, underlying_price, min_pop=0.6):
    suggestions = []
    opts = option_chain.get('options', [])
    headlines = fetch_rss()
    text = ' '.join([h['title'] for h in headlines[:5]])
    sent_label, sent_score = SENT.score(text)
    for opt in opts:
        try:
            if opt.get('type','P')!='P': continue
            strike = float(opt.get('strike'))
            bid = float(opt.get('bid') or 0.0)
            ask = float(opt.get('ask') or 9999.0)
            mid = (bid+ask)/2.0
            oi = int(opt.get('oi') or 0)
            iv = float(opt.get('impliedVol') or 0.3)
            # naive expiry handling
            expiry = opt.get('expiry','2099-01-01')
            # dte filter simple
            T = 30/365.0
            pop = pop_long_put(underlying_price, strike, mid, iv, T, r=0.0)
            liq = liquidity_score(oi,bid,ask)
            if sent_label in ('Bearish','Bullish','Neutral') and pop>=min_pop and liq>0.1:
                suggestions.append({'symbol':symbol,'type':'long_put','strike':strike,'expiry':expiry,'mid':mid,'iv':iv,'pop':pop,'liquidity':liq,'sentiment':{'label':sent_label,'score':sent_score},'conid':opt.get('conid')})
        except Exception:
            continue
    suggestions = sorted(suggestions, key=lambda s: s['pop']*0.5 + s['sentiment']['score']*0.3 + s['liquidity']*0.2, reverse=True)
    return suggestions
