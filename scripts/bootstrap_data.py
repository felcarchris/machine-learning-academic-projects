from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def build_dataset(rows: int = 240, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    brand_tiers = rng.choice(["mainstream", "premium", "economy"], size=rows, p=[0.5, 0.2, 0.3])
    fuel_type = rng.choice(["gasoline", "hybrid", "electric"], size=rows, p=[0.6, 0.25, 0.15])
    vehicle_age_years = rng.integers(1, 10, size=rows)
    mileage_km = rng.integers(5_000, 140_000, size=rows)
    dealer_rating = rng.uniform(3.0, 5.0, size=rows).round(2)

    base_price = 85_000 - vehicle_age_years * 3_800 - mileage_km * 0.11
    base_price += np.where(brand_tiers == "premium", 18_000, 0)
    base_price += np.where(brand_tiers == "economy", -10_000, 0)
    base_price += np.where(fuel_type == "electric", 20_000, 0)
    base_price += np.where(fuel_type == "hybrid", 9_000, 0)
    price = np.clip(base_price + rng.normal(0, 6_500, size=rows), 18_000, 160_000).round(0)

    certified_score = (
        (dealer_rating - 4.0) * 2.3
        + np.where(brand_tiers == "premium", 0.9, 0)
        + np.where(fuel_type == "electric", 0.7, 0)
        - vehicle_age_years * 0.18
        - mileage_km / 80_000
    )
    probability = 1 / (1 + np.exp(-certified_score))
    used_certified = (probability > 0.5).astype(int)

    return pd.DataFrame(
        {
            "price": price.astype(int),
            "mileage_km": mileage_km.astype(int),
            "vehicle_age_years": vehicle_age_years.astype(int),
            "dealer_rating": dealer_rating,
            "fuel_type": fuel_type,
            "brand_tier": brand_tiers,
            "used_certified": used_certified,
        }
    )


if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    build_dataset().to_csv(RAW_DIR / "synthetic_used_cars.csv", index=False)
