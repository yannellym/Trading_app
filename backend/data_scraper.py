import requests
from bs4 import BeautifulSoup

RSS = ['https://finance.yahoo.com/rss/topstories', 'https://www.reuters.com/finance']

def fetch_rss():
    items = []
    for url in RSS:
        try:
            r = requests.get(url, timeout=8)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, 'xml')
            for it in soup.find_all('item')[:8]:
                items.append({'title': it.title.text if it.title else '', 'link': it.link.text if it.link else ''})
        except Exception:
            continue
    return items
