"""
Generate synthetic mobile-money transaction traffic for training.

Produces per-minute aggregated rows with realistic Uganda mobile-money
patterns: salary days, evening peaks, and high-demand periods.
Columns: minute_of_day, day_of_month, is_salary_day, evening_peak, txn_type_mix_*, avg_amount, transactions
"""
import os
import argparse
import numpy as np
import pandas as pd
from datetime import datetime, timedelta


TXN_TYPES = ["cash_in", "cash_out", "transfer", "bill_payment"]


def _is_salary_day(day_of_month):
    # emulate common salary days in Uganda (e.g., 25th and 1st)
    return day_of_month in (1, 25)


def generate_traffic_data(num_minutes=24 * 60, start_date=None, output_path="data/raw/traffic.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    if start_date is None:
        start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    else:
        start = pd.to_datetime(start_date)

    rows = []
    rng = np.random.default_rng(42)

    for i in range(num_minutes):
        ts = start + timedelta(minutes=i)
        hour = ts.hour
        day = ts.day

        # base transaction rate
        base = 20

        # salary day bump
        if _is_salary_day(day):
            base += 200  # large daily salary distribution

        # evening peak (typical mobile-money use)
        evening_peak = 1 if 18 <= hour <= 22 else 0
        if evening_peak:
            base += 80 + rng.integers(0, 40)

        # lunchtime small bump
        if 12 <= hour <= 13:
            base += 30

        # random daily variability
        noise = rng.poisson(lam=5)
        transactions = max(0, base + noise + rng.integers(-5, 10))

        # transaction mix probability influenced by time
        mix = rng.dirichlet([2 if t == "cash_in" else 1 for t in TXN_TYPES])

        avg_amount = float(rng.normal(20000 if _is_salary_day(day) else 5000, 2000))

        row = {
            "timestamp": ts.isoformat(),
            "minute_of_day": hour * 60 + ts.minute,
            "day_of_month": day,
            "is_salary_day": int(_is_salary_day(day)),
            "evening_peak": evening_peak,
            "transactions": int(transactions),
            "avg_amount": max(100.0, avg_amount),
        }
        # add mix columns
        for tname, p in zip(TXN_TYPES, mix):
            row[f"mix_{tname}"] = float(p)

        rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    print(f"Generated {len(df)} minutes to {output_path}")
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--minutes", type=int, default=24 * 60)
    parser.add_argument("--start", default=None)
    parser.add_argument("--output", default="data/raw/traffic.csv")
    args = parser.parse_args()
    generate_traffic_data(args.minutes, args.start, args.output)
