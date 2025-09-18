
from __future__ import annotations
import argparse, os, tempfile
from dotenv import load_dotenv
import pandas as pd
from src.utils.logging import get_logger
from src.config import config as _
from src.data.loader import load_ohlcv
from src.signals.rules import rule_signal
from src.signals.external import fetch_external_signals, blend
from src.backtest.engine import backtest

log = get_logger("main")

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["backtest", "paper"], default="backtest")
    p.add_argument("--asset", default="BTC-USD")
    p.add_argument("--timeframe", default="1h")
    p.add_argument("--start", default="2024-01-01")
    p.add_argument("--end", default="2024-06-01")
    p.add_argument("--use-lstm", action="store_true", help="Train a tiny LSTM for demo")
    return p.parse_args()

def main():
    load_dotenv()
    args = parse_args()

    df = load_ohlcv(args.asset, args.start, args.end, args.timeframe)
    base_sig = rule_signal(df)

    # (Optional) External signals
    with tempfile.TemporaryDirectory() as tmp:
        ext = fetch_external_signals(tmp)
    ext_sig = blend(ext)
    if ext_sig is not None:
        # Blend: majority vote 50% base + 50% external
        comb = (base_sig.reindex(df.index).fillna(0) + ext_sig.reindex(df.index).fillna(0)).clip(-1, 1)
        signal = comb
        log.info("Using blended signal (rules + external)")
    else:
        signal = base_sig
        log.info("Using rule-based signal")

    # Backtest
    out = backtest(df["close"], signal)
    print(out.tail())

    if args.mode == "paper":
        from src.trading.alpaca import AlpacaPaper
        brk = AlpacaPaper()
        # Naive: if last signal long -> buy; short -> sell (DRY mode print)
        last = int(signal.iloc[-1])
        qty = 0.001
        if last > 0:
            brk.place_order(args.asset, "buy", qty)
        elif last < 0:
            brk.place_order(args.asset, "sell", qty)
        else:
            log.info("No position change.")

if __name__ == "__main__":
    main()
