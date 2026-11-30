### Overview

Mellum2 Thinking is the reasoning model of JetBrains' Mellum2 family. It writes a chain of thought inside `<think>...</think>` before the answer, and JetBrains recommends it for complex debugging, multi-step planning, agentic workflows and math-heavy tasks ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking)). It is a Mixture-of-Experts model with 12B total and 2.5B active parameters and a native context of 131,072 tokens ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking/blob/main/config.json)). For direct answers without a reasoning trace, use [Mellum2 Instruct](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct).

### Usage notes

- Sample at `temperature=0.6`, `top_p=0.95` and `top_k=20` ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking#quickstart)). The OpenAI client has no `top_k` argument, so pass it in `extra_body`.
- To skip the reasoning, pass `extra_body={"chat_template_kwargs": {"enable_thinking": False}}`: the chat template then starts the answer with an empty think block ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking/blob/main/chat_template.jinja)). The model card does not document this mode, so JetBrains points to the Instruct model for direct answers.
- This recipe serves 32,768 tokens of context, and the prompt, the reasoning and the answer share them. The `max_tokens=81920` in the [model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking#quickstart) example does not fit, so size `max_tokens` to what is left after your prompt.
- Tool calls are written as JSON inside `<tool_call></tool_call>` tags ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking/blob/main/chat_template.jinja)), and the endpoint returns them as standard `tool_calls`.

With the client from [Send a request](#send-a-request):

```python
response = client.chat.completions.create(
    model="JetBrains/Mellum2-12B-A2.5B-Thinking",
    messages=[{"role": "user", "content": "Is 1024 a power of 2? Explain your reasoning."}],
    temperature=0.6,
    top_p=0.95,
    max_tokens=16384,
    extra_body={"top_k": 20},
)
```
