# M1.3: Inside an LLM (Embeddings, Attention and Transformers)

## Mental model
Text → Tokens → Embeddings → Transformer layers + attention → Next-token probabilities

## Embeddings
- A token ID is only a label. Nearby IDs are not nearby in meaning.
- Each ID picks a row in a learned table: a **vector** of numbers.
- Tokens used in similar ways tend to get similar vectors.
- Transformer layers update vectors using context (`bank` near river vs near loan).

## Parameters
- Parameters are the numbers learned during training.
- 8B = about 8 billion parameters.
- More parameters give more capacity, but need more memory and compute.
- Bigger is not automatically better: data, training and the task matter.

| Model | 16-bit | 4-bit |
|---|---|---|
| 8B | 16 GB | 4 GB |
| 70B | 140 GB | 35 GB |
| 400B | 800 GB | 200 GB |

(Weights only. Running a model needs extra memory.)

## Attention
- A token looks at other tokens and takes information from the relevant ones.
- **Query:** what the token is looking for.
- **Key:** what each token offers for matching.
- **Value:** the information passed on.
- **Scores** (query vs key) become weights that add up to 1 (softmax).
- **Causal attention:** a token sees only itself and earlier tokens.
- **Heads:** several attention calculations side by side.

## Dense vs Mixture-of-Experts (MoE)
- **Dense:** every parameter is used for every token.
- **MoE:** feed-forward layers are split into experts, and a router picks a few for each token.
- **Total parameters** mostly decide the memory needed.
- **Active parameters** mostly decide compute per token.
- Mixtral 8x7B: about 47B total and 13B active (not 56B, as some layers are shared).

## My experiments
- `embeddings.py`: cosine similarity, profit vs revenue 0.99, profit vs banana 0.17 (made-up vectors).
- `params.py`: memory by model size.
- `attention.py`: softmax turned made-up scores into weights (animal 0.82).
- Transformer Explainer: watched GPT-2 attention and next-token predictions.
- `moe.py`: same memory (23.5 GB at 4-bit), only 28% active for Mixtral.

## Interview line
Tokens become vectors, transformer layers refine them using attention, and the final vector is turned into probabilities for the next token.

