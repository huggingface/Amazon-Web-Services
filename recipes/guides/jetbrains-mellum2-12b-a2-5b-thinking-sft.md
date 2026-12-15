### Overview

Mellum2 Thinking SFT is JetBrains' research checkpoint after supervised fine-tuning (SFT). Use it to study reasoning fine-tuning, compare training stages, or apply further preference tuning or reinforcement learning with verifiable rewards (RLVR). For production reasoning, the model card points to [Mellum2 Thinking](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking) ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT)).

The checkpoint comes from [Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base) after three epochs of SFT on data with reasoning traces. It writes its reasoning inside `<think>...</think>`. It uses the Mellum2 Mixture-of-Experts architecture: 12B total parameters, 2.5B active per token, 28 layers, 64 experts per layer and 8 routed per token, sliding-window attention over 1,024 tokens in three of every four layers, and a 131,072-token native context ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT/blob/main/config.json)).

In JetBrains' own evaluation, this SFT checkpoint scores higher than the final Thinking model on LiveCodeBench v6 (75.1 against 69.9) and lower on AIME (20.0 against 58.4) and on BFCL v3 tool use (60.5 against 69.4) ([evaluation table](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking#evaluation)).

### Usage notes

The model card samples at `temperature=0.6`, `top_p=0.95` and `top_k=20`, the same settings as the final Thinking model ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT#quickstart)). Pass `top_k` in `extra_body`. vLLM returns the reasoning trace in `message.reasoning` and the answer in `message.content`:

```python
response = client.chat.completions.create(
    model="JetBrains/Mellum2-12B-A2.5B-Thinking-SFT",
    messages=[{"role": "user", "content": "Is 1024 a power of 2? Explain your reasoning."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"top_k": 20},
)
print(response.choices[0].message.reasoning)
print(response.choices[0].message.content)
```

The shared Thinking chat template accepts `extra_body={"chat_template_kwargs": {"enable_thinking": False}}`, which starts the answer with an empty think block ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT/blob/main/chat_template.jinja)); the model card does not document this mode.

For tool calling, the template lists your `tools` in the system prompt and the model answers with JSON calls inside `<tool_call></tool_call>` tags, which the endpoint returns as standard `tool_calls`.

This configuration serves a 32,768-token window shared by the prompt, reasoning and answer. The model card's `max_tokens=81920` example assumes the native 131,072-token window. Set `max_tokens` to fit the space remaining after your prompt.
