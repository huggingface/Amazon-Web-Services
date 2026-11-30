### Overview

Hy-MT3 is the third generation of Tencent's Hy multilingual translation models. It comes in three sizes, [1.8B](https://huggingface.co/tencent/Hy-MT3-1.8B), 7B and [30B-A3B](https://huggingface.co/tencent/Hy-MT3-30B-A3B) (a Mixture-of-Experts), and covers 102 languages, up from 38 in Hy-MT2. Compared with Hy-MT2, Tencent reports fewer mistranslations, omissions and additions on real-world data, and better adherence to translation instructions such as terminology, style and format constraints ([model card](https://huggingface.co/tencent/Hy-MT3-7B)).

The 7B model is a dense transformer with 32 layers and grouped-query attention (32 query heads, 8 KV heads), and its config allows positions up to 262,144 ([config.json](https://huggingface.co/tencent/Hy-MT3-7B/blob/main/config.json)). Tencent also publishes [FP8](https://huggingface.co/tencent/Hy-MT3-7B-FP8) and [GGUF](https://huggingface.co/tencent/Hy-MT3-7B-GGUF) versions of it.

### Usage notes

The model is trained on instruction-style prompts, and the model card lists templates for default translation, terminology, style, personalization, delimiters and structured data, each in a Chinese and an English version ([model card](https://huggingface.co/tencent/Hy-MT3-7B#hy-mt3-translation-task-instruction-examples-chinese-english-comparison)). Write language names in full, using Chinese names in Chinese prompts and English names in English prompts. The model has no default system prompt.

For the 1.8B and 7B models, Tencent recommends `temperature=0.7`, `top_p=0.6`, `top_k=20`, `repetition_penalty=1.05` and `max_tokens=4096`. The model's `generation_config.json` sets `top_p=0.8`, and this recipe's engine (vLLM) applies it to requests that do not set their own, so send the card's values explicitly. `top_k` and `repetition_penalty` go in `extra_body`:

```python
source_text = "今天天气真好。"
response = client.chat.completions.create(
    model="tencent/Hy-MT3-7B",
    messages=[{
        "role": "user",
        "content": (
            "Translate the following text into English. Note that you should only output "
            f"the translated result without any additional explanation:\n\n{source_text}"
        ),
    }],
    temperature=0.7,
    top_p=0.6,
    max_tokens=4096,
    extra_body={"top_k": 20, "repetition_penalty": 1.05},
)
print(response.choices[0].message.content)
```

This endpoint has no reasoning or tool calling; every request is a translation instruction and its result. The card lists an inference context of 8,192 tokens, and this recipe serves a 32,768-token window shared by the prompt and the output.
