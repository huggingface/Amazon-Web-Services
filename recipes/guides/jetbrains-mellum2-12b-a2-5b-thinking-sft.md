### Overview

Mellum2 Thinking SFT is a research checkpoint from JetBrains: the Mellum2 Thinking training pipeline stopped after supervised fine-tuning. JetBrains released it for studying the reasoning SFT stage on its own, for running your own post-training (preference tuning, RLVR) on top of it, and for comparison with the final model. For production reasoning, the model card points to [Mellum2 Thinking](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking) ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT)).

The checkpoint comes from [Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base) after three epochs of SFT on data that carries reasoning traces, and like the final model it writes its reasoning inside `<think>...</think>`. The architecture is the same as every Mellum2 checkpoint: a 12B-total, 2.5B-active Mixture-of-Experts with 28 layers, 64 experts per layer and 8 routed per token, sliding-window attention over 1,024 tokens in three of every four layers, and a 131,072-token native context ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT/blob/main/config.json)).

The RL stage that follows this checkpoint changes the results in both directions. In JetBrains' own evaluation, this SFT checkpoint scores higher than the final Thinking model on LiveCodeBench v6 (75.1 against 69.9) and lower on AIME (20.0 against 58.4) and on BFCL v3 tool use (60.5 against 69.4) ([evaluation table](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking#evaluation)).

### Usage notes

The model card samples at `temperature=0.6`, `top_p=0.95` and `top_k=20`, the same settings as the final Thinking model ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT#quickstart)). Pass `top_k` in `extra_body`. With this recipe's engine (vLLM), the reasoning trace arrives in `message.reasoning` and the answer in `message.content`:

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

The chat template is the one the Thinking model uses. It accepts `extra_body={"chat_template_kwargs": {"enable_thinking": False}}`, which starts the answer with an empty think block ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking-SFT/blob/main/chat_template.jinja)); the model card does not document this mode.

For tool calling, the template lists your `tools` in the system prompt and the model answers with JSON calls inside `<tool_call></tool_call>` tags, which the endpoint returns as standard `tool_calls`.

This recipe serves a 32,768-token window shared by the prompt and the output, reasoning included. The card's example sets `max_tokens=81920` for the native 131,072-token window; here `max_tokens` has to fit in what the prompt leaves.
