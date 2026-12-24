import tiktoken

enc = tiktoken.get_encoding("o200k_base")

text = "Tokenization is unbelievably useful."
ids = enc.encode(text)
pieces = [enc.decode([i]) for i in ids]

print("Characters:", len(text))
print("Words:", len(text.split()))
print("Tokens:", len(ids))
print("IDs:", ids)
print("Pieces:", pieces)
