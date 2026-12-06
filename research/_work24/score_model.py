import random
CRITERIA = ["ledger_cost", "latency_fit", "portability", "delivery", "obligations"]
WEIGHTS = [0.30, 0.25, 0.20, 0.15, 0.10]      # assumption: base weights, sum 1.0
OPTIONS = {                                   # assumption: ordinal 1 (poor) to 5 (good)
    "A rent merchant GPU": [3, 4, 4, 5, 4],
    "B rent custom ASIC":  [2, 3, 2, 4, 4],
    "C colocate own GPUs": [5, 4, 3, 2, 3],
}
def total(scores, w):
    return sum(s * x for s, x in zip(scores, w))
def ranking(w):
    return sorted(OPTIONS, key=lambda k: -total(OPTIONS[k], w))
def shifted(w, i, new):                       # set weight i, rescale the rest to sum 1
    rest = sum(w) - w[i]
    return [new if j == i else x * (1 - new) / rest for j, x in enumerate(w)]
def uniform_prior(rng):                       # prior 1: uniform over all weightings
    g = [rng.gammavariate(1.0, 1.0) for _ in WEIGHTS]
    return [x / sum(g) for x in g]
def near_base_prior(rng):                     # prior 2: each base weight times 0.5 to 2, rescaled
    g = [x * rng.uniform(0.5, 2.0) for x in WEIGHTS]
    return [x / sum(g) for x in g]
print("base:", [(k, round(total(OPTIONS[k], WEIGHTS), 2)) for k in ranking(WEIGHTS)])
for i, x in ((0, 0.34), (0, 0.35), (3, 0.15), (3, 0.10)):   # one weight moved, rest rescaled
    print(CRITERIA[i], x, "->", ranking(shifted(WEIGHTS, i, x))[0])
for name, prior in (("uniform", uniform_prior), ("near base", near_base_prior)):
    rng, wins, n = random.Random(17), dict.fromkeys(OPTIONS, 0), 10000
    for _ in range(n):
        wins[ranking(prior(rng))[0]] += 1
    print(name, {k: round(v / n, 2) for k, v in wins.items()})
