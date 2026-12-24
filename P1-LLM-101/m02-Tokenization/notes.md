# M1.2: Tokenization

## Characters, words and tokens
- **Character:** one letter, space or symbol.
- **Word:** text separated by spaces.
- **Token:** a chunk the model reads: a word, part of a word or punctuation.
- **Token ID:** the number that stands for a token. The model works with these numbers.
- Reusable pieces let a model build new or rare words.
- Different tokenizers can split the same text differently.

## Languages, numbers and code (tokenizer: o200k_base)
| Text | Words | Tokens | Tokens per word |
|---|---|---|---|
| English | 10 | 11 | 1.1 |
| Hindi | 12 | 20 | 1.7 |
| Hinglish | 12 | 15 | 1.2 |
| Code | 7 | 11 | 1.6 |
| Numbers | 4 | 18 | 4.5 |
| Emojis | 4 | 9 | 2.2 |

- Hindi used about 1.8 times as many tokens as English for about the same meaning.
- These are results for short samples, so the ratios will differ for other text.

## Why tokens matter
- **Cost:** APIs charge per token, usually with separate input and output prices.
- **Latency:** more output tokens usually means a longer wait.
- **Context window:** more tokens fill it faster.
- **Spelling and counting:** the model sees chunks, not letters. `strawberry` became `st`, `raw`, `berry`.
- **Arithmetic:** numbers split into chunks can make calculations less reliable.

## Cost formula
cost per request = (input tokens x input price + output tokens x output price) / 1,000,000

Prices are per million tokens. With made-up prices of $1 (input) and $4 (output), and 100,000 requests:
- English (11 in, 11 out): $5.50
- Hindi (20 in, 20 out): $10.00

## My experiments
- `tokens.py`: 36 characters, 4 words, 6 tokens. `Tokenization` split into `Token` + `ization`.
- `compare.py`: compared token counts across languages, code, numbers and emojis.
- `cost.py`: estimated monthly cost and split `strawberry` into pieces.

## Interview line
Two texts with similar word counts can have very different token counts, so their cost and latency can differ too.

