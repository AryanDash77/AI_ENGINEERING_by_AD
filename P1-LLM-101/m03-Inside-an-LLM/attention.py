import math

words = ["animal", "cross", "street"]
scores = [3.0, 0.5, 1.0]   # how relevant each is to "it"

exps = [math.exp(s) for s in scores]
weights = [e / sum(exps) for e in exps]

for word, weight in zip(words, weights):
    print(f"{word:7} {weight:.2f}")

    