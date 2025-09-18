
from src.data.loader import load_ohlcv

def test_loader_shape():
    df = load_ohlcv("BTC-USD", "2024-01-01", "2024-01-10", "1h")
    assert {"open","high","low","close","volume"} <= set(df.columns)
    assert len(df) > 10
