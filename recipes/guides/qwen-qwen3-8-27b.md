### Overview

Qwen3.8-27B is a dense vision-language model in the Qwen3.8 family. It accepts text, images and video for coding, professional work, research and long-running agentic tasks. Thinking is on by default ([model card](https://huggingface.co/Qwen/Qwen3.8-27B)).

The language model has 27B parameters across 64 layers arranged in 16 blocks. Each block contains three Gated DeltaNet layers, a form of linear attention, followed by one Gated Attention layer with 24 query heads and 4 KV heads. The checkpoint also includes a multi-token prediction (MTP) head. The native context is 262,144 tokens, and the card describes extending it to about 1M with YaRN ([model card](https://huggingface.co/Qwen/Qwen3.8-27B#model-overview)).

This configuration serves the BF16 weights. Qwen also publishes an FP8 version, [Qwen3.8-27B-FP8](https://huggingface.co/Qwen/Qwen3.8-27B-FP8).

### Usage notes

Qwen recommends two sets of sampling parameters ([model card](https://huggingface.co/Qwen/Qwen3.8-27B#best-practices)):

- Thinking mode: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`.
- Non-thinking mode: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`.

If the model repeats itself, the card suggests raising `presence_penalty` anywhere between 0 and 2, at the risk of occasional language mixing. vLLM returns the reasoning trace in `message.reasoning` and the answer in `message.content`.

Control thinking through chat template arguments. Set `enable_thinking=False` for direct answers. `reasoning_effort` sets the reasoning depth to `xhigh` (the default), `medium` or `low`, and `preserve_thinking=True` (the default) keeps earlier reasoning in the prompt. This call asks for a direct answer with the non-thinking settings:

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

This configuration serves a 32,768-token window shared by the prompt, reasoning and answer, below the native 262,144-token limit. The card's output budgets for agentic work (up to 262,144 tokens of reasoning and 131,072 of final answer) assume a much longer window, so requests can reach `finish_reason="length"` before completing their reasoning or answer.
