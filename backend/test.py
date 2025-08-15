import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HOST = 'localhost'
PORT = '5000'
BASE = f"https://{HOST}:{PORT}/v1/api/iserver"

def test_option_chain(symbol):
    url = f"{BASE}/marketdata/chains?symbol={symbol}"
    print(f"Requesting URL: {url}")
    try:
        r = requests.get(url, verify=False)
        print(f"Status code: {r.status_code}")
        print("Response text:")
        print(r.text)
        r.raise_for_status()
        print("Response JSON:")
        print(r.json())
    except Exception as e:
        print(f"Error fetching option chain: {e}")

test_option_chain('AAPL')
