
import pandas as pd

def ema(series: pd.Series, n: int) -> pd.Series:
    return series.ewm(span=n, adjust=False).mean()

def rsi(series: pd.Series, n: int = 14) -> pd.Series:
    delta = series.diff()
    up = (delta.clip(lower=0)).rolling(n).mean()
    down = (-delta.clip(upper=0)).rolling(n).mean()
    rs = up / (down + 1e-9)
    return 100 - (100 / (1 + rs))

def rule_signal(df: pd.DataFrame, ema_fast=12, ema_slow=26, rsi_period=14) -> pd.Series:
    f = ema(df["close"], ema_fast)
    s = ema(df["close"], ema_slow)
    r = rsi(df["close"], rsi_period)
    signal = pd.Series(0, index=df.index)
    signal[(f > s) & (r > 50)] = 1
    signal[(f < s) & (r < 50)] = -1
    return signal
