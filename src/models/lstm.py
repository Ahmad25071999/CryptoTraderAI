
from __future__ import annotations
import torch, torch.nn as nn
import pandas as pd
import numpy as np

class PriceLSTM(nn.Module):
    def __init__(self, input_size=1, hidden_size=64, num_layers=2, dropout=0.1):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers=num_layers, dropout=dropout, batch_first=True)
        self.head = nn.Linear(hidden_size, 1)

    def forward(self, x):
        y, _ = self.lstm(x)
        y = self.head(y[:, -1])
        return y

def to_sequences(series: pd.Series, window: int=48):
    x, y = [], []
    arr = series.values.astype(np.float32)
    for i in range(len(arr) - window):
        x.append(arr[i:i+window])
        y.append(arr[i+window])
    x = torch.tensor(np.array(x)).unsqueeze(-1)  # [B, T, 1]
    y = torch.tensor(np.array(y)).unsqueeze(-1)  # [B, 1]
    return x, y

def train_lstm(prices: pd.Series, epochs=3, window=48, lr=1e-3) -> PriceLSTM:
    model = PriceLSTM()
    x, y = to_sequences(prices, window=window)
    optim = torch.optim.Adam(model.parameters(), lr=lr)
    lossf = nn.MSELoss()
    for ep in range(epochs):
        optim.zero_grad()
        pred = model(x)
        loss = lossf(pred, y)
        loss.backward()
        optim.step()
    return model

def signal_from_lstm(model: PriceLSTM, prices: pd.Series, window=48) -> pd.Series:
    x, _ = to_sequences(prices, window=window)
    with torch.no_grad():
        preds = []
        for i in range(len(x)):
            preds.append(model(x[i:i+1]).item())
    preds = pd.Series(preds, index=prices.index[window:])
    # Simple: if next predicted > current -> long; else short
    curr = prices.iloc[window:]
    sig = (preds > curr).astype(int) * 2 - 1  # {1,-1}
    return sig
