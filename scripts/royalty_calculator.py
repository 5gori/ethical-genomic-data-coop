#!/usr/bin/env python3
"""
AfriData Coop — Royalty Calculator & Cohort Simulator
Pure Python utility demonstrating the 20-30% platform fee model.
"""

from dataclasses import dataclass
from typing import List
import random

@dataclass
class AccessEvent:
    buyer: str
    fee_usd: float
    platform_cut: float = 0.25  # 25% default

class RoyaltyEngine:
    def __init__(self, platform_fee: float = 0.25):
        self.platform_fee = platform_fee
        self.total_distributed = 0.0

    def process(self, event: AccessEvent, contributor_count: int) -> dict:
        if contributor_count <= 0:
            return {"error": "No contributors"}
        platform = event.fee_usd * self.platform_fee
        pool = event.fee_usd - platform
        per_person = pool / contributor_count
        self.total_distributed += pool
        return {
            "buyer": event.buyer,
            "total_fee": event.fee_usd,
            "platform_share": round(platform, 2),
            "contributor_pool": round(pool, 2),
            "per_contributor": round(per_person, 4),
            "contributors": contributor_count
        }

def simulate_pilot(num_accesses: int = 10, avg_fee: float = 75.0, contributors: int = 500):
    engine = RoyaltyEngine(0.25)
    results = []
    for i in range(num_accesses):
        fee = avg_fee * random.uniform(0.7, 1.4)
        event = AccessEvent(buyer=f"PharmaPilot-{i+1}", fee_usd=round(fee, 2))
        results.append(engine.process(event, contributors))
    return {
        "total_accesses": num_accesses,
        "total_distributed_to_citizens": round(engine.total_distributed, 2),
        "avg_per_contributor": round(engine.total_distributed / contributors, 4),
        "sample_events": results[:3]
    }

if __name__ == "__main__":
    print("=== AfriData Coop Royalty Simulator ===")
    sim = simulate_pilot()
    print(f"Total distributed to citizens: ${sim['total_distributed_to_citizens']}")
    print(f"Average per contributor: ${sim['avg_per_contributor']}")
    print("Sample events:")
    for e in sim["sample_events"]:
        print(f"  {e['buyer']}: ${e['per_contributor']} each to {e['contributors']} people")
