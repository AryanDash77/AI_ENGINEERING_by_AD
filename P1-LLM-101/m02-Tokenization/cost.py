import tiktoken

enc = tiktoken.get_encoding("o200k_base")

INPUT_PRICE = 1.0
OUTPUT_PRICE = 4.0

def monthly_cost(input_tokens, output_tokens, requests):
    one = (input_tokens*INPUT_PRICE + output_tokens*OUTPUT_PRICE) / 1_000_000
    return one*requests

print("English: ", monthly_cost(11, 11, 100_000))
print("Hindi: ", monthly_cost(20, 20, 100_000))

ids = enc.encode("strawberry")
print([enc.decode([i]) for i in ids])
