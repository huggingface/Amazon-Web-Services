### Overview

Mellum2 Thinking is the reasoning model of JetBrains' Mellum2 family. Before its final answer it writes a chain of thought inside `<think>...</think>`, and JetBrains recommends it for complex debugging, multi-step planning, agentic workflows and math-heavy tasks ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking)).

It is a Mixture-of-Experts model with 12B total and 2.5B active parameters. Each of its 28 layers holds 64 experts and routes every token to 8 of them. Attention follows a fixed pattern: three layers of sliding-window attention over 1,024 tokens, then one layer of full attention, for a native context of 131,072 tokens ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking/blob/main/config.json)).

JetBrains trained it from [Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base) with supervised fine-tuning, then reinforcement learning with verifiable rewards (RLVR) on a harder data mix that includes long-form math. [Thinking SFT](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT) is the checkpoint from before that RL stage. For direct answers without a reasoning trace, use [Mellum2 Instruct](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct).

### Usage notes

JetBrains samples this model at `temperature=0.6`, `top_p=0.95` and `top_k=20` ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking#quickstart)). The OpenAI client has no `top_k` argument, so pass it in `extra_body`. With this recipe's engine (vLLM), the text between the think tags arrives in `message.reasoning` and the answer in `message.content`:

```python
response = client.chat.completions.create(
    model="JetBrains/Mellum2-12B-A2.5B-Thinking",
    messages=[{"role": "user", "content": "Is 1024 a power of 2? Explain your reasoning."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"top_k": 20},
)
print(response.choices[0].message.reasoning)
print(response.choices[0].message.content)
```

The chat template accepts `enable_thinking`. With `extra_body={"chat_template_kwargs": {"enable_thinking": False}}` it starts the answer with an empty think block, so the model skips the trace ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking/blob/main/chat_template.jinja)). The model card does not document this mode; for direct answers JetBrains recommends the Instruct model instead.

For tool calling, the chat template lists your `tools` in the system prompt and asks the model to write each call as JSON with `name` and `arguments` inside `<tool_call></tool_call>` tags. The endpoint parses these into standard `tool_calls`, and tool results go back as `tool` messages.

This recipe serves a 32,768-token window, a quarter of the native 131,072, and the prompt and the generated tokens, reasoning included, share it. The `max_tokens=81920` in the model card's example assumes the full native window and does not fit here, so size `max_tokens` to what is left after your prompt.
