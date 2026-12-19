# Banking Query Classifier

A small Python project that routes fictional customer questions and prepares a prompt for a support agent to review. Everything runs locally using the Python standard library.

## Try it

Run `python banking_queries.py` with Python 3.9 or later. The program checks nine examples, prints a sample prompt, and lets you enter fictional questions. Press Enter on an empty line to exit.

| Sample question | Route | Prompt focus |
| --- | --- | --- |
| I lost my card | cards | Identify the issue and suggest official support |
| My transfer is pending | transfers | Ask about the displayed status |
| I need a monthly statement | statements | Ask for dates and file format |
| Where are branches? | review | Request manual review |

## How it works

1. Lowercase the text and extract English words.
2. Count words in six synthetic training messages per category.
3. Score known words using multinomial Naive Bayes with equal class priors and add-one smoothing. Adding log probabilities avoids multiplying very small numbers.
4. Route ties and messages without known words to manual review. Otherwise, select a category-specific prompt and append the original question.

## Evaluation and limits

Run `python -m unittest -v` to check the nine held-out examples, fallback behavior and prompt selection. The nine examples reuse training vocabulary, so the result says little about real customer messages. Common words can trigger incorrect routing, and the model cannot reliably handle multiple requests in one message.

Use fictional examples only. The script generates prompt text locally. It has no LLM connection and sends no replies.
