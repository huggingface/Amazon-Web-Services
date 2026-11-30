### Overview

Llama 3.1 8B Instruct is the smallest instruction-tuned model of Meta's Llama 3.1 collection, released on July 23, 2024 next to [70B](https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct) and [405B](https://huggingface.co/meta-llama/Llama-3.1-405B-Instruct) versions. Meta tuned it with supervised fine-tuning and reinforcement learning from human feedback for multilingual assistant-style chat, and it supports eight languages: English, German, French, Italian, Portuguese, Hindi, Spanish and Thai. It takes text in and writes text and code, with a knowledge cutoff of December 2023 ([model card](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)).

It is a dense transformer with 32 layers and grouped-query attention (32 query heads, 8 KV heads). Compared with [Meta Llama 3 8B Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct), it extends the context from 8,192 to 131,072 tokens through RoPE scaling and adds tool use to the chat template ([model files](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/main)).

### Usage notes

The model's `generation_config.json` sets `temperature=0.6` and `top_p=0.9`, and this recipe's engine (vLLM) applies these defaults to requests that do not set their own.

The chat template writes a system header with the knowledge cutoff and a "Today Date" line, which defaults to 26 Jul 2024. Pass the real date through the template's `date_string` argument when it matters to the answer:

```python
response = client.chat.completions.create(
    model="meta-llama/Llama-3.1-8B-Instruct",
    messages=[{"role": "user", "content": "How many days are left until the end of the year?"}],
    extra_body={"chat_template_kwargs": {"date_string": "30 Nov 2026"}},
)
print(response.choices[0].message.content)
```

Tool calling uses Llama 3.1's JSON format: the chat template puts your `tools` into the first user message and asks the model to answer with `{"name": ..., "parameters": ...}`, which the endpoint returns as standard `tool_calls` ([prompt format](https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_1/)). Two limits follow from the template. The model makes one tool call per turn, and the template raises an error on an assistant message with more than one. The conversation needs a user message, since the tool definitions go into it.

This recipe serves a 32,768-token window, a quarter of the native 131,072, shared by the prompt and the output.
