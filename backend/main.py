from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging
from .ibkr_client import get_option_chain, place_order, ping
from .trade_suggester import suggest_for_ticker
from .trade_logger import log_suggestion, log_executed

app = FastAPI(title='Options Trading Assistant - Backend')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or specify your frontend URL like ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SuggestRequest(BaseModel):
    symbol: str
    min_pop: float = 0.6

class OrderRequest(BaseModel):
    acctId: str
    conid: int
    secType: str = 'OPT'
    orderType: str = 'LMT'
    price: float
    quantity: int
    action: str

@app.get('/ping')
async def api_ping():
    return ping()

@app.post('/suggest')
async def suggest(req: SuggestRequest):
    try:
        chain = get_option_chain(req.symbol)
        if 'error' in chain:
            raise HTTPException(status_code=502, detail=chain.get('error'))
        underlying_price = chain.get('underlying', 0.0) if isinstance(chain, dict) else 0.0
        suggestions = suggest_for_ticker(req.symbol.upper(), chain, underlying_price, min_pop=req.min_pop)
        for s in suggestions:
            log_suggestion(req.symbol.upper(), s)
        return {'symbol': req.symbol.upper(), 'suggestions': suggestions[:10]}
    except Exception as e:
        logging.exception(f"Error in /suggest for symbol {req.symbol}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/order')
async def send_order(req: OrderRequest):
    payload = {
        'acctId': req.acctId, 'conid': req.conid, 'secType': req.secType,
        'orderType': req.orderType, 'price': req.price, 'quantity': req.quantity, 'action': req.action
    }
    res = place_order(payload)
    log_executed(req.acctId, payload, res)
    return {'order_payload': payload, 'broker_response': res}
