"""List-price cost meter. Prices live in data/derived/prices.csv and are committed."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import lru_cache

from .data import DERIVED

PRICES = DERIVED / "prices.csv"


@dataclass(frozen=True)
class Price:
    provider: str
    model: str
    input_per_m: float
    cached_input_per_m: float
    cache_write_per_m: float
    output_per_m: float


@lru_cache
def load() -> dict[str, Price]:
    out = {}
    with open(PRICES) as f:
        for r in csv.DictReader(f):
            out[r["model"]] = Price(
                r["provider"], r["model"],
                float(r["input_per_m"]), float(r["cached_input_per_m"]),
                float(r["cache_write_per_m"]), float(r["output_per_m"]),
            )
    return out


def cost_usd(model: str, input_tokens: int, cached_input_tokens: int,
             cache_write_tokens: int, output_tokens: int) -> float:
    p = load()[model]
    return (
        input_tokens * p.input_per_m
        + cached_input_tokens * p.cached_input_per_m
        + cache_write_tokens * p.cache_write_per_m
        + output_tokens * p.output_per_m
    ) / 1_000_000
