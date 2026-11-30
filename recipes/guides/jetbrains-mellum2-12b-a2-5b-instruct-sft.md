### Overview

Mellum2 Instruct SFT is a research checkpoint from JetBrains: the Mellum2 Instruct training pipeline stopped after supervised fine-tuning. JetBrains released it for studying the SFT stage on its own, for running your own post-training (preference tuning, RLVR) on top of it, and for comparison with the final model. For production instruction following, the model card points to [Mellum2 Instruct](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct) ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT)).

The checkpoint comes from [Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base) after three epochs of SFT on a mix of coding, agentic, tool use, instruction following, general chat, identity and safety data. It answers directly, without a reasoning trace. The architecture is the same as every Mellum2 checkpoint: a 12B-total, 2.5B-active Mixture-of-Experts with 28 layers, 64 experts per layer and 8 routed per token, sliding-window attention over 1,024 tokens in three of every four layers, and a 131,072-token native context ([config.json](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT/blob/main/config.json)).

The RL stage that follows mostly lifts tool use and math. In JetBrains' own evaluation, this checkpoint scores 43.1 on BFCL v3 against 66.3 for the final Instruct model, and 29.9 on AIME against 41.7. It has the lower HarmBench harmful rate of the two, 8.4 against 23.1 ([evaluation table](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct#evaluation)).

### Usage notes

The model card samples at `temperature=0.6`, `top_p=0.95` and `top_k=20`, the same settings as the final Instruct model ([model card](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT#quickstart)). Pass `top_k` in `extra_body`:

```python
response = client.chat.completions.create(
    model="JetBrains/Mellum2-12B-A2.5B-Instruct-SFT",
    messages=[{"role": "user", "content": "Write a Python function to reverse a string."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"top_k": 20},
)
print(response.choices[0].message.content)
```

For tool calling, the chat template lists your `tools` in the system prompt and the model answers with JSON calls inside `<tool_call></tool_call>` tags, which the endpoint returns as standard `tool_calls` ([chat template](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct-SFT/blob/main/chat_template.jinja)). Given the BFCL gap above, expect less reliable calls than from the final Instruct model.

This recipe serves a 32,768-token window shared by the prompt and the output. The card's example sets `max_tokens=81920` for the native 131,072-token window; here `max_tokens` has to fit in what the prompt leaves.
