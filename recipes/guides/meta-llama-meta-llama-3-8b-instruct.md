### Overview

Meta Llama 3 8B Instruct is the smaller instruction-tuned model of the original Llama 3 release from April 18, 2024, alongside a [70B](https://huggingface.co/meta-llama/Meta-Llama-3-70B-Instruct) version. Meta tuned it with supervised fine-tuning and reinforcement learning from human feedback for assistant-style chat in English, which is its only intended language. It accepts text and generates text and code, with a knowledge cutoff of March 2023 ([model card](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)).

It is a dense transformer with 32 layers, grouped-query attention (32 query heads, 8 KV heads), a 128,256-token vocabulary and an 8,192-token context ([model files](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct/tree/main)). Its successor, [Llama 3.1 8B Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct), extends the context to 131,072 tokens, adds seven more languages and supports tool calling.

### Usage notes

Meta's examples sample at `temperature=0.6` and `top_p=0.9`, and the model's `generation_config.json` sets the same values ([model card](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct#use-with-transformers)):

```python
response = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Explain grouped-query attention in two sentences."},
    ],
    temperature=0.6,
    top_p=0.9,
)
print(response.choices[0].message.content)
```

The chat template supports only system, user and assistant turns. This endpoint does not support tool calling.

This configuration serves the full native 8,192-token window, shared by the prompt and output. For longer documents or conversations, consider Llama 3.1 8B Instruct, whose native context is 131,072 tokens.
