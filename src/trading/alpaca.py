
import os, time
from dataclasses import dataclass

@dataclass
class Order:
    side: str
    qty: float

class AlpacaPaper:
    def __init__(self):
        self.key = os.getenv("ALPACA_API_KEY")
        self.secret = os.getenv("ALPACA_SECRET_KEY")
        self.base = os.getenv("ALPACA_PAPER_BASE", "https://paper-api.alpaca.markets")
        if not (self.key and self.secret):
            print("[alpaca] WARN: missing API keys; running in DRY mode")

    def place_order(self, symbol: str, side: str, qty: float):
        # Placeholder: print instead of live order
        print(f"[alpaca] {side.upper()} {qty} {symbol} (DRY)")
        return Order(side=side, qty=qty)
