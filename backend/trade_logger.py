import sqlite3, os, json, datetime
DB='trades.db'
if not os.path.exists(DB):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('CREATE TABLE suggestions(id INTEGER PRIMARY KEY, ts TEXT, symbol TEXT, payload TEXT)')
    c.execute('CREATE TABLE executed(id INTEGER PRIMARY KEY, ts TEXT, symbol TEXT, payload TEXT, response TEXT)')
    conn.commit(); conn.close()

def log_suggestion(symbol,payload):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('INSERT INTO suggestions(ts,symbol,payload) VALUES (?,?,?)',(str(datetime.datetime.utcnow()),symbol,json.dumps(payload)))
    conn.commit(); conn.close()

def log_executed(symbol,payload,response):
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('INSERT INTO executed(ts,symbol,payload,response) VALUES (?,?,?,?)',(str(datetime.datetime.utcnow()),symbol,json.dumps(payload),json.dumps(response)))
    conn.commit(); conn.close()
