"""A synthetic replay of two opening states. Python 3.9+, offline.

All amounts are invented units. Each purchase costs 100. All three orders
come before any of the positions settle. A losing position releases its
cost less the stated loss. No partial fills, fees or financing are modelled.
This is a teaching example. No historical inputs are used.
"""

import json

ORDERS = (("A", 8), ("B", 11), ("C", 5))
COST = 100
SETUPS = {"carry_forward": (100, 300), "fresh_start": (300, 300)}


def replay(available, allowed):
    cash = available
    bought = []
    blocked = []
    for name, loss in ORDERS:
        if name not in allowed:
            continue
        if cash < COST:
            blocked.append(name)
            continue
        cash -= COST
        bought.append((name, loss))
    cash += sum(COST - loss for _, loss in bought)
    return {"available_at_open": available,
            "bought": [name for name, _ in bought],
            "blocked": blocked, "realized_pnl": cash - available}


def compare(baseline_cash, candidate_cash):
    baseline = replay(baseline_cash, {"A", "B", "C"})
    candidate = replay(candidate_cash, {"B", "C"})
    return {"baseline": baseline, "candidate": candidate,
            "difference": candidate["realized_pnl"] - baseline["realized_pnl"]}


def run():
    cases = {name: compare(*cash) for name, cash in SETUPS.items()}
    carry = cases["carry_forward"]
    fresh = cases["fresh_start"]
    checks = (
        carry["baseline"]["bought"] == ["A"],
        carry["baseline"]["blocked"] == ["B", "C"],
        fresh["baseline"]["bought"] == ["A", "B", "C"],
        carry["candidate"] == fresh["candidate"],
        carry["candidate"]["realized_pnl"] == -16,
        carry["baseline"]["realized_pnl"] == -8,
        fresh["baseline"]["realized_pnl"] == -24,
        (carry["difference"], fresh["difference"]) == (-8, 8),
    )
    if not all(checks):
        raise ValueError("The synthetic replay failed its reference checks.")
    return {"evidence": "Synthetic example", "cases": cases}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
