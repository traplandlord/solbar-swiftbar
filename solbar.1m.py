#!/usr/bin/env python3
# <bitbar.title>SOLbar — Solana Price</bitbar.title>
# <bitbar.version>1.0.0</bitbar.version>
# <bitbar.author>traplordvee626</bitbar.author>
# <bitbar.author.github>traplordvee626</bitbar.author.github>
# <bitbar.desc>Shows SOL price and 24h change in the macOS menu bar (SwiftBar/BitBar).</bitbar.desc>
# <bitbar.dependencies>python3, certifi</bitbar.dependencies>
# <bitbar.abouturl>https://github.com/traplordvee626/solbar-swiftbar</bitbar.abouturl>

import json, ssl, urllib.request, datetime

try:
    import certifi
    CAFILE = certifi.where()
except Exception:
    CAFILE = None

API = "https://api.coingecko.com/api/v3/simple/price?ids=solana&vs_currencies=usd&include_24h_change=true"
BINANCE = "https://api.binance.com/api/v3/ticker/price?symbol=SOLUSDT"

def get_json(url):
    ctx = ssl.create_default_context(cafile=CAFILE) if CAFILE else ssl.create_default_context()
    with urllib.request.urlopen(url, timeout=6, context=ctx) as r:
        return json.loads(r.read().decode())

price = None
chg = None
err = None

try:
    data = get_json(API)
    sol = data.get("solana", {})
    price = sol.get("usd")
    chg = sol.get("usd_24h_change")
except Exception as e:
    err = str(e)

if price is None:
    try:
        b = get_json(BINANCE)
        price = float(b.get("price"))
    except Exception as e2:
        err = (err or "") + (" | " if err else "") + str(e2)

arrow = "▲" if (isinstance(chg, (int, float)) and chg >= 0) else "▼"
if chg is None or not isinstance(chg, (int, float)):
    header = f"SOL ${price:,.2f}" if price is not None else "SOL: ? • ⚠️"
else:
    header = f"SOL ${price:,.2f} ({arrow}{abs(chg):.2f}%)"

color = "#27ae60" if (isinstance(chg, (int, float)) and chg >= 0) else "#e74c3c"
print(f"{header} | color={color}")
print("---")
print("Open CoinGecko | href=https://www.coingecko.com/en/coins/solana")
print("Open TradingView | href=https://www.tradingview.com/symbols/SOLUSD/")
print("Open Binance | href=https://www.binance.com/en/trade/SOL_USDT")
print("---")
print("Refresh | refresh=true")
print(f"Last update: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
if err:
    print("---")
    print(f"Last error: {err}")
