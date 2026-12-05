"""Weighted-sum scoring with a robustness check (illustrative; scores are judgements, not evidence)."""
import random

CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]            # assumption: base weights, sum 1.0
OPTIONS = {                                           # assumption: ordinal 1 (poor) to 5 (good)
    "A rent merchant GPU":  [3, 4, 4, 5, 4],
    "B rent custom ASIC":   [4, 3, 2, 4, 4],
    "C colocate own GPUs":  [5, 4, 3, 2, 3],
}

def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))

def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))

def shifted(w, i, new):
    """Set weight i to `new` and rescale the others so that the sum stays 1."""
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]

def dirichlet(rng, n):
    g = [rng.gammavariate(1.0, 1.0) for _ in range(n)]
    return [x / sum(g) for x in g]

if __name__ == "__main__":
    print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
    for i, name in enumerate(CRITERIA):                # one-at-a-time: weight to 0.40
        r = ranking(shifted(WEIGHTS, i, 0.40))
        print(f"{name:12s} weight 0.40 -> first: {r[0]}")
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(dirichlet(rng, len(CRITERIA)))[0]] += 1
    print("share first over", n, "random weights:", {k: round(v / n, 2) for k, v in wins.items()})
