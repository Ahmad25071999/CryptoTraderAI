
import os, requests, tempfile, shutil, subprocess, pathlib, pandas as pd

def fetch_external_signals(tmp_dir: str) -> list[pd.Series]:
    repos = os.getenv("EXTERNAL_SIGNALS_REPOS", "").split(",")
    signals = []
    base = pathlib.Path(tmp_dir)
    base.mkdir(parents=True, exist_ok=True)
    for repo in [r.strip() for r in repos if r.strip()]:
        # Shallow clone read-only
        name = repo.split("/")[-1].replace(".git", "")
        dest = base / name
        try:
            subprocess.run(["git", "clone", "--depth", "1", repo, str(dest)], check=True, capture_output=True)
            # Convention: a CSV 'signals.csv' with columns: timestamp, signal
            csv = dest / "signals.csv"
            if csv.exists():
                s = pd.read_csv(csv, parse_dates=["timestamp"], index_col="timestamp")["signal"].astype(int)
                signals.append(s)
        except Exception as e:
            print(f"[external] skip {repo}: {e}")
        finally:
            shutil.rmtree(dest, ignore_errors=True)
    return signals

def blend(signals: list[pd.Series]) -> pd.Series | None:
    if not signals:
        return None
    df = pd.concat(signals, axis=1).fillna(0)
    return df.mean(axis=1).round().clip(-1, 1)
