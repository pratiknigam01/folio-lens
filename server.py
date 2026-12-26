"""Loopback only. Fetch daily INR prices without receiving portfolio quantities."""
import json
import math
import re
import time
import webbrowser
from datetime import datetime, timezone, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote
from urllib.request import Request, urlopen

HOST = '127.0.0.1:8765'
IST = timezone(timedelta(hours=5, minutes=30))
cache = {}


def history(symbol):
    if not re.fullmatch(r'[A-Z0-9][A-Z0-9&.-]{0,24}\.(NS|BO)', symbol):
        raise ValueError('Invalid ticker')
    now = time.monotonic()
    if symbol in cache and now - cache[symbol][0] < 600:
        return cache[symbol][1]
    url = 'https://query1.finance.yahoo.com/v8/finance/chart/' + quote(symbol)
    request = Request(url + '?interval=1d&range=1y', headers={'User-Agent': 'Mozilla/5.0'})
    with urlopen(request, timeout=12) as response:
        data = json.load(response)['chart']['result'][0]
    meta = data['meta']
    if meta['currency'] != 'INR' or meta['symbol'].upper() != symbol:
        raise ValueError('Unexpected currency or symbol')
    prices = {datetime.fromtimestamp(t, IST).date().isoformat(): p
              for t, p in zip(data['timestamp'], data['indicators']['quote'][0]['close'])
              if p and math.isfinite(p) and p > 0}
    if len(prices) < 2:
        raise ValueError('Insufficient history')
    cache[symbol] = now, prices
    return prices


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.headers.get('Host') != HOST or self.headers.get('Sec-Fetch-Site', 'none') not in ('same-origin', 'none'):
            return self.send_error(403)
        if self.path == '/':
            body = Path(__file__).with_name('index.html').read_bytes()
            mime = 'text/html'
        elif self.path.startswith('/prices/'):
            try:
                body = json.dumps(history(unquote(self.path[8:]))).encode()
            except Exception:
                return self.send_error(502, 'Price history unavailable')
            mime = 'application/json'
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Frame-Options', 'DENY')
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8765), Handler) as server:
        print('Open http://' + HOST + '  •  Ctrl+C to stop')
        webbrowser.open('http://' + HOST)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
