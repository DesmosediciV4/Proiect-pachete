from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


OUTPUT_DIR = Path(__file__).parent / "data"
SEED = 42
ROWS = 1500


def build_dataset(rows: int = ROWS, seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    categories = {
        "Electrocasnice": (350, 1600),
        "Telefoane": (500, 4200),
        "Laptopuri": (1800, 7000),
        "Gaming": (250, 2600),
        "TV": (1200, 5200),
        "Fashion": (80, 500),
        "Casa si gradina": (100, 1400),
    }
    cities = [
        "Bucuresti",
        "Cluj-Napoca",
        "Iasi",
        "Timisoara",
        "Constanta",
        "Brasov",
        "Craiova",
        "Ploiesti",
        "Sibiu",
        "Oradea",
    ]
    payment_methods = ["Card", "Ramburs", "Rate online", "Transfer"]
    delivery_types = ["Curier", "Easybox", "Ridicare showroom"]
    genders = ["F", "M"]
    loyalty_tiers = ["Standard", "Genius", "Business"]

    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")

    chosen_categories = rng.choice(list(categories), size=rows, p=[0.16, 0.18, 0.12, 0.16, 0.12, 0.14, 0.12])
    base_prices = np.array([rng.uniform(*categories[cat]) for cat in chosen_categories])
    quantity = rng.integers(1, 5, size=rows)
    discount = rng.choice([0, 5, 10, 15, 20, 25], size=rows, p=[0.18, 0.20, 0.26, 0.18, 0.12, 0.06])
    age = np.clip(rng.normal(34, 10, size=rows).round(), 18, 65).astype(int)

    city_series = rng.choice(cities, size=rows, p=[0.26, 0.11, 0.10, 0.10, 0.09, 0.09, 0.08, 0.07, 0.05, 0.05])
    delivery_time = np.clip(
        rng.normal(2.2, 0.8, size=rows) + np.where(city_series == "Bucuresti", -0.4, 0.2),
        1,
        6,
    ).round(1)
    gross_value = base_prices * quantity
    order_value = (gross_value * (1 - discount / 100)).round(2)

    return_probability = (
        0.05
        + 0.004 * discount
        + 0.05 * (delivery_time > 3.5)
        + 0.03 * np.isin(chosen_categories, ["Fashion", "Telefoane"])
    )
    returned = rng.binomial(1, np.clip(return_probability, 0.03, 0.45))

    rating = np.clip(
        4.8
        - 0.25 * returned
        - 0.18 * (delivery_time - 2.0)
        + rng.normal(0, 0.35, size=rows),
        1,
        5,
    ).round(1)

    df = pd.DataFrame(
        {
            "order_id": np.arange(100001, 100001 + rows),
            "order_date": rng.choice(dates, size=rows),
            "city": city_series,
            "customer_id": rng.integers(20000, 20800, size=rows),
            "customer_age": age,
            "customer_gender": rng.choice(genders, size=rows, p=[0.47, 0.53]),
            "loyalty_tier": rng.choice(loyalty_tiers, size=rows, p=[0.56, 0.31, 0.13]),
            "product_category": chosen_categories,
            "quantity": quantity,
            "unit_price": base_prices.round(2),
            "discount_pct": discount,
            "order_value": order_value,
            "payment_method": rng.choice(payment_methods, size=rows, p=[0.48, 0.22, 0.21, 0.09]),
            "delivery_type": rng.choice(delivery_types, size=rows, p=[0.44, 0.38, 0.18]),
            "delivery_time_days": delivery_time,
            "returned": returned,
            "rating": rating,
        }
    ).sort_values("order_date")

    missing_age = rng.choice(df.index, size=50, replace=False)
    missing_rating = rng.choice(df.index, size=40, replace=False)
    missing_delivery = rng.choice(df.index, size=35, replace=False)
    df.loc[missing_age, "customer_age"] = np.nan
    df.loc[missing_rating, "rating"] = np.nan
    df.loc[missing_delivery, "delivery_time_days"] = np.nan

    return df.reset_index(drop=True)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = build_dataset()
    df.to_csv(OUTPUT_DIR / "emag_orders.csv", index=False)
    df.to_json(OUTPUT_DIR / "emag_orders.json", orient="records", force_ascii=False, indent=2, date_format="iso")
    print(f"Saved {len(df)} rows to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
