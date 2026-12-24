# M1.1: What an LLM Actually Is

## Next-token prediction
- A **token** is a small piece of text: a word, part of a word or punctuation.
- An LLM gives a probability to each possible next token.
- Generation is a loop: **predict → choose → append → repeat**.
- **Sampling** chooses by probability, so output can vary.
- **Greedy** always takes the most probable token, and can loop.

## Why one model does many tasks
- It continues text, and most language tasks can be written as text.
- Changing the prompt changes the task: summarising, classifying, translating, extracting, coding.
- Training on varied text teaches grammar, facts, styles and some reasoning patterns.
- Further training teaches it to follow instructions.

## What an LLM is not
| Not a | Why | In practice |
|---|---|---|
| Database | No exact, reliable records | Keep real data in a database |
| Search engine | Looks nothing up on its own | Connect a search tool |
| Deterministic program | Output can vary | Validate the output |
| Store of answers | Generates text each time | It can be confidently wrong |

## Where capability comes from
- Better data
- More compute
- Larger models (bigger is not always better)
- Better training

## My experiments
- `bigram.py`: counted which word follows which, then generated text.
  - One word of context, then two words.
  - Random output varied between runs. Greedy output stayed the same.
- `tasks.py`: one news line, four prompts (summarise, classify, translate, extract).
  - The "5 words" summary had 6 words. Check exact constraints in code.

## Interview line
An LLM generates text by repeatedly predicting a next token from the tokens before it, and choosing one.

