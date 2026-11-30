### Overview

Mellum2 Instruct is the direct-answer model of JetBrains' Mellum2 family. It answers without an externalized chain of thought, and JetBrains recommends it for interactive chat, code assistance, tool use and instruction following where latency matters ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct)).

It is a Mixture-of-Experts model with 12B total and 2.5B active parameters. Each of its 28 layers holds 64 experts and routes every token to 8 of them. Three of every four layers use sliding-window attention over 1,024 tokens and the fourth uses full attention, for a native context of 131,072 tokens ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct/blob/main/config.json)).

JetBrains trained it from [Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base) with supervised fine-tuning, then reinforcement learning with verifiable rewards (RLVR) on math, executable coding, tool use, instruction following, reasoning and knowledge tasks. [Instruct SFT](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT) is the checkpoint from before that RL stage. When a task needs explicit reasoning before the answer, use [Mellum2 Thinking](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking).

### Usage notes

JetBrains samples this model at `temperature=0.6`, `top_p=0.95` and `top_k=20` ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct#quickstart)). The OpenAI client has no `top_k` argument, so pass it in `extra_body`:

```python
response = client.chat.completions.create(
    model="JetBrains/Mellum2-12B-A2.5B-Instruct",
    messages=[{"role": "user", "content": "Write a Python function to reverse a string."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"top_k": 20},
)
print(response.choices[0].message.content)
```

For tool calling, the chat template lists your `tools` in the system prompt and asks the model to write each call as JSON with `name` and `arguments` inside `<tool_call></tool_call>` tags; the endpoint returns these as standard `tool_calls`. Tool results go back as messages with the `tool` role, which the template wraps in `<tool_response>` tags ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct/blob/main/chat_template.jinja)).

This recipe serves a 32,768-token window, a quarter of the native 131,072, shared by the prompt and the output. The card's example sets `max_tokens=81920`, which assumes the native window; here `max_tokens` has to fit in what the prompt leaves.
