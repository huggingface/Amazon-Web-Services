### Overview

DeepSeek-V4.1-Flash-1017 is a minor update to [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash). DeepSeek reports gains in reasoning, coding, agentic and visual benchmarks, for example Terminal-Bench 4.0 from 31.2 to 42.3, together with shorter outputs and shorter task execution times ([model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)).

The model is a multimodal Mixture-of-Experts that takes images and text and writes text. DeepSeek counts 552B backbone parameters plus 196B parameters of Engram, a conditional memory module that looks up embeddings by the n-grams of the input. Its 40 layers are split into a 20-layer causal encoder and a 20-layer decoder whose global KV is projected from the encoder output, so the model activates 8B parameters per token during prefill and 16B during decode. Every layer combines a 128-token sliding window with compressed sparse attention over the rest of the context, which reaches one million tokens ([technical report](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf), [config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/config.json)). Each token is routed to 6 of 384 experts plus one shared expert, and the checkpoint stores the experts in FP4 and the other quantized weights in FP8.

### Usage notes

DeepSeek recommends `temperature=1.0` and `top_p=1.0`, with a 1M-token context window and `max_tokens` of at least 256K ([model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017#minimal-inference)). This recipe serves a 32,768-token window shared by the prompt and the output, so plan for far shorter generations than the card assumes.

In thinking mode the model reasons inside `<think>...</think>` before answering, and a numeric reasoning effort from 1 to 100 sets how long it thinks. The named levels map to `low` = 50, `high` = 75 and `max` = 100, and `high` is the default ([prompt encoding](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/encoding/README.md)). DeepSeek's evaluation shows efforts between 60 and 80 recovering most of the accuracy of 100 at less than half the output tokens, and suggests keeping `max` for the hardest tasks ([technical report](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)).

On this endpoint thinking is on unless you turn it off, and the effort goes in as `reasoning_effort`, either a level name or an integer, using the levels from DeepSeek's [prompt encoding](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/encoding/README.md). With this recipe's engine (vLLM), the trace arrives in `message.reasoning`. In a window this size a long trace can use up `max_tokens` and return an empty `content` with `finish_reason="length"`, so turn thinking off for short answers:

```python
response = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4.1-Flash-1017",
    messages=[{"role": "user", "content": "What is 17*19? Return only the integer."}],
    temperature=1.0,
    top_p=1.0,
    extra_body={"chat_template_kwargs": {"thinking": False}},
)
print(response.choices[0].message.content)
```

To keep thinking on at a moderate effort, pass `extra_body={"chat_template_kwargs": {"reasoning_effort": 60}}` instead.

The release has no Jinja chat template. DeepSeek documents its prompt format in the [`encoding`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/encoding/README.md) reference implementation, and this recipe's engine builds prompts in that format for you. The model writes tool calls as DSML tag blocks, which the endpoint returns as standard `tool_calls`; when tools are declared, the encoding keeps the reasoning of every earlier turn in the prompt. Images go in as `image_url` content parts.
