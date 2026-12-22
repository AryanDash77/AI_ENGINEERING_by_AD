import random
from collections import Counter, defaultdict

text = "the market went up today . the market went down today . the market went up again ."
words = text.split()

# 1. "Training": count what follows each word
follows = defaultdict(Counter)                  # keeps a separate tally of followers for each word.
for current, nxt in zip(words, words[1:]):
    follows[current][nxt] += 1

# 2. Predict: turn counts into probabilities
def predict(word):
    counts = follows[word]
    total = sum(counts.values())
    return {w: c/total for w,c in counts.items()}

# 3. Generate: predict, choose, append, repeat
def generate(start, n):
    output = [start]
    for _ in range(n):
        probs = predict(output[-1])
        choice = random.choices(list(probs), weights=list(probs.values()))[0]
        output.append(choice)
    return " ".join(output)

def generate_greedy(start, n):
    output = [start]
    for _ in range(n):
        probs = predict(output[-1])
        choice = max(probs, key=probs.get)
        output.append(choice)
    return " ".join(output)

follows2 = defaultdict(Counter)
for first, second, third in zip(words, words[1:], words[2:]):
    follows2[(first, second)][third] += 1

def predict2(first, second):
    counts = follows2[(first, second)]
    total = sum(counts.values())
    return {w: c / total for w, c in counts.items()}

print(predict2("market", "went"))

def generate2(first, second, n):
    output = [first, second]
    for _ in range(n):
        probs = predict2(output[-2], output[-1])
        if not probs:
            break
        choice = random.choices(list(probs), weights=list(probs.values()))[0]
        output.append(choice)
    return " ".join(output)

print(generate2("the", "market", 10))

# print(predict("went"))
# print(generate_greedy("the", 10))

print(follows2[("market", "went")])
print(follows2[("went", "up")])
