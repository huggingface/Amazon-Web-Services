### Overview

Qwen3.8-27B is the dense, deployment-sized member of the Qwen3.8 family. It is a native vision-language model that reads images and video next to text, aimed at coding, professional work, research and long-horizon agentic tasks, and it thinks before answering by default ([model card](https://huggingface.co/Qwen/Qwen3.8-27B)).

The language model has 27B parameters in 64 layers, and most of them skip standard attention. The layers come in 16 blocks of four: three Gated DeltaNet layers, a form of linear attention, followed by one Gated Attention layer with 24 query heads and 4 KV heads. The checkpoint also carries a multi-token prediction (MTP) head. The native context is 262,144 tokens, and the card describes extending it to about 1M with YaRN ([model card](https://huggingface.co/Qwen/Qwen3.8-27B#model-overview)).

This recipe serves the BF16 weights. Qwen also publishes an FP8 version, [Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8).

### Usage notes

Qwen recommends two sets of sampling parameters ([model card](https://huggingface.co/Qwen/Qwen3.8-27B#best-practices)):

- Thinking mode: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`.
- Non-thinking mode: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`.

If the model repeats itself, the card suggests raising `presence_penalty` anywhere between 0 and 2, at the risk of occasional language mixing. With this recipe's engine (vLLM), the reasoning trace arrives in `message.reasoning` and the answer in `message.content`.

Thinking is controlled through chat template arguments. `enable_thinking` turns it off, `reasoning_effort` sets its depth to `xhigh` (the default), `medium` or `low`, and `preserve_thinking`, on by default, keeps the reasoning of earlier turns in the prompt. This call asks for a direct answer with the non-thinking settings:

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Give me three primes above 100."}],
    temperature=0.7,
    top_p=0.8,
    presence_penalty=1.5,
    extra_body={"top_k": 20, "chat_template_kwargs": {"enable_thinking": False}},
)
print(response.choices[0].message.content)
```

To keep thinking on at a lower depth, pass `extra_body={"chat_template_kwargs": {"reasoning_effort": "low"}}` instead. The card warns that in multi-turn agentic tasks a lower effort can cost more overall, through failed steps and retries. With preserved thinking, send each earlier assistant turn back with its reasoning, as the card's example does in the `reasoning_content` field.

Tools go in the standard `tools` parameter and calls come back as `tool_calls`. Images go in as `image_url` content parts, as in the card's examples.

This recipe serves a 32,768-token window, an eighth of the native 262,144, and the prompt and the output, reasoning included, share it. The card's output budgets for agentic work (up to 262,144 tokens of reasoning and 131,072 of final answer) assume a much longer window, so long reasoning runs here stop with `finish_reason="length"` well before those numbers.
