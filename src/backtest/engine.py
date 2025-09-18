
from __future__ import annotations
import pandas as pd

def backtest(prices: pd.Series, signal: pd.Series, fee_bps=5, starting_cash=10000):
    signal = signal.reindex(prices.index).fillna(0).astype(int)
    pos = signal.shift().fillna(0)  # enter at next bar
    rets = prices.pct_change().fillna(0)
    strat = (pos * rets).rename("strategy")
    after_fee = strat - (abs(signal.diff().fillna(0)) * (fee_bps / 1e4))
    equity = (1 + after_fee).cumprod() * starting_cash
    out = pd.DataFrame({"price": prices, "signal": signal, "equity": equity})
    return out
