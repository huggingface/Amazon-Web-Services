### Overview

Gemma 4 26B A4B is the Mixture-of-Experts member of Google DeepMind's Gemma 4 family, and this checkpoint is its instruction-tuned version. It reads text and images, writes text, and supports a configurable thinking mode and native function calling. Google positions it as a fast alternative to the dense [Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it): with 3.8B of its 25.2B parameters active per token, it runs almost as fast as a 4B model ([model card](https://huggingface.co/google/gemma-4-26B-A4B-it)).

Each of its 30 layers routes a token to 8 of 128 experts plus one shared expert. Attention is hybrid: most layers use sliding-window attention over 1,024 tokens, 5 of the 30 use global attention, and the last layer is always global. The native context is 262,144 tokens, and a vision encoder of about 550M parameters handles images at variable aspect ratio and resolution ([model card](https://huggingface.co/google/gemma-4-26B-A4B-it#models-overview), [config.json](https://huggingface.co/google/gemma-4-26B-A4B-it/blob/main/config.json)). Unlike the smaller E2B, E4B and 12B models of the family, it takes no audio input.

### Usage notes

Google uses one sampling configuration for every use case: `temperature=1.0`, `top_p=0.95` and `top_k=64` ([model card](https://huggingface.co/google/gemma-4-26B-A4B-it#best-practices)). Pass `top_k` in `extra_body`.

Thinking is off by default in the chat template. Turn it on per request with `enable_thinking`; with this recipe's engine (vLLM), the reasoning arrives in `message.reasoning` and the answer in `message.content`:

```python
response = client.chat.completions.create(
    model="google/gemma-4-26B-A4B-it",
    messages=[{"role": "user", "content": "How many prime numbers are there below 50?"}],
    temperature=1.0,
    top_p=0.95,
    extra_body={"top_k": 64, "chat_template_kwargs": {"enable_thinking": True}},
)
print(response.choices[0].message.reasoning)
print(response.choices[0].message.content)
```

In multi-turn conversations, the card asks you to send back only the final answer of earlier turns, without their thoughts, except for turns that made tool calls, where the thinking should stay. The model has a `system` role, and tools go in the standard `tools` parameter, with calls returned as `tool_calls`.

For images, send an `image_url` content part and place it before the text, as the card recommends. The model encodes each image into a visual token budget of 70, 140, 280, 560 or 1,120 tokens: higher budgets keep more detail for OCR, documents and small text, lower ones suit captioning, classification and video frames.

This recipe serves a 65,536-token window, a quarter of the native 262,144, shared by the prompt, the images and the output.
