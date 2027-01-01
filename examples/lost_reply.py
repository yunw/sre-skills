"""Replay a lost acknowledgement against two fictional in-memory order stores."""
from collections import defaultdict
from decimal import Decimal


def replay(deduplicate):
    ledger = defaultdict(list)

    def create(key, lose_reply=False):
        if not deduplicate or not ledger[key]:
            ledger[key].append(f"{key}-{len(ledger[key]) + 1}")
        if lose_reply:
            raise TimeoutError("reply lost after commit")
        return ledger[key][-1]

    try:
        create("a", lose_reply=True)
    except TimeoutError:
        pass
    original, = ledger["a"]
    retry = create("a")
    control = create("b")
    print(f"Client: retry OK ({retry}), control OK ({control}); ledger: {dict(ledger)}")
    return retry == original and ledger["a"] == [original] and ledger["b"] == [control]


if __name__ == "__main__":
    print("Policy: require replay PASS and >20% production budget remaining.")
    print("Production: 30 days, 99.9% event SLO, 100000 eligible, 80 bad.")
    allowed = 100000 * (1 - Decimal("0.999"))
    remaining = (allowed - 80) / allowed
    for build, fixed in [("broken", False), ("fixed", True)]:
        passed = replay(fixed)
        blockers = []
        if not passed:
            blockers.append("duplicate order")
        if remaining <= Decimal("0.20"):
            blockers.append(f"budget remaining {remaining:.0%}")
        decision = "HOLD: " + ", ".join(blockers) if blockers else "PROCEED"
        print(f"{build}: replay {'PASS' if passed else 'FAIL'}; {decision}")
