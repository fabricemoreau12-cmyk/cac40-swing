"""Collecte des séries journalières de contexte de marché (pour la recherche de signaux CAC 40).

Une série par fichier CSV dans data/marches/ (Date,Open,High,Low,Close). Une série indisponible est ignorée
sans faire échouer le workflow ; l'historique déjà collecté est conservé et complété.
"""
import argparse, pathlib, sys
import pandas as pd
import yfinance as yf

SERIES = {
    "SP500": "^GSPC",        # S&P 500 — clôture à 22 h (Bruxelles), après Paris
    "NASDAQ100": "^NDX",
    "DAX": "^GDAXI",
    "EUROSTOXX50": "^STOXX50E",
    "VIX": "^VIX",           # volatilité implicite S&P 500
    "VSTOXX": "^V2TX",       # volatilité implicite Euro Stoxx 50 (peut être indisponible sur Yahoo)
    "EURUSD": "EURUSD=X",
    "US10Y": "^TNX",         # rendement du T-bond 10 ans (x10)
    "SP500_FUT": "ES=F",     # contrat à terme S&P 500
    "PETROLE_BRENT": "BZ=F",
    "OR": "GC=F",
}


def fetch(ticker: str) -> pd.DataFrame:
    df = yf.Ticker(ticker).history(period="max", interval="1d", auto_adjust=False)
    if df is None or df.empty:
        raise RuntimeError("aucune donnée")
    df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
    df = df[["Open", "High", "Low", "Close"]].dropna(subset=["Close"])
    df.index.name = "Date"
    return df[~df.index.duplicated(keep="last")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/marches")
    out = pathlib.Path(ap.parse_args().out); out.mkdir(parents=True, exist_ok=True)
    ok = 0
    for name, tk in SERIES.items():
        f = out / f"{name}.csv"
        try:
            new = fetch(tk)
            if f.exists():
                old = pd.read_csv(f, index_col="Date", parse_dates=True)
                new = pd.concat([old[~old.index.isin(new.index)], new]).sort_index()
            new.round(4).to_csv(f)
            ok += 1
            print(f"{name:14s} {tk:10s} {len(new):6d} séances  {new.index[0].date()} → {new.index[-1].date()}")
        except Exception as e:  # noqa: BLE001
            print(f"{name:14s} {tk:10s} ÉCHEC : {e}", file=sys.stderr)
    print(f"{ok}/{len(SERIES)} séries à jour")


if __name__ == "__main__":
    main()
