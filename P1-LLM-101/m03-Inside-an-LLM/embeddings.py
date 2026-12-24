import math

token_ids = {"profit": 0, "revenue": 1, "banana": 2}

table = [
    [0.9, 0.8, 0.1],   # profit
    [0.8, 0.9, 0.2],   # revenue
    [0.1, 0.0, 0.9],   # banana
]

def embed(word):
    return table[token_ids[word]]

def similarity(a,b):
    dot = sum(x*y for x,y in zip(a,b))
    length_a = math.sqrt(sum(x*x for x in a))
    length_b = math.sqrt(sum(y*y for y in b))
    return dot/(length_a*length_b)

print(similarity(embed("profit"), embed("revenue")))
print(similarity(embed("profit"), embed("banana")))
