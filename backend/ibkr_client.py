import requests, urllib3, os
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HOST = os.getenv('IBKR_GATEWAY_HOST','localhost')
PORT = os.getenv('IBKR_GATEWAY_PORT','5100')
BASE = f"https://{HOST}:{PORT}/v1/api/iserver"

def _url(path): return BASE + path

def safe_get(path, params=None):
    try:
        r = requests.get(_url(path), params=params, timeout=5, verify=False)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {'error': str(e)}

def ping():
    return safe_get('/status')

def get_option_chain(symbol: str):
    path = f'/marketdata/chains?symbol={symbol}'
    res = safe_get(path)
    if res and 'error' not in res:
        return res
    return {'error': 'Could not fetch option chain from IBKR gateway. Ensure gateway is running and you are logged in.'}


def place_order(order: dict):
    try:
        r = requests.post(_url('/iserver/account/orders'), json=order, timeout=10, verify=False)
        r.raise_for_status()
        return r.json()
    except Exception as e:
        return {'error': str(e)}
