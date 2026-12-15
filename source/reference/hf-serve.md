# hf-serve

[hf-serve](https://github.com/huggingface/hf-serve) is an experimental inference server for Transformers, Diffusers, and Sentence Transformers. Hugging Face uses it in [PyTorch inference Deep Learning Containers (DLCs)](./dlcs#inference).

On Amazon SageMaker AI, the DLC starts hf-serve for you. It loads your model, responds to health checks, and runs inference on incoming requests. You don't need to install hf-serve separately or write a serving script.

To deploy a model from the Hub, set `MODEL_ID` and `TASK` in the SageMaker model's container environment. For example, set `MODEL_ID=sentence-transformers/all-MiniLM-L6-v2` and `TASK=sentence-similarity` to compare sentences. If you already use `HF_MODEL_ID` and `HF_TASK`, hf-serve [accepts these aliases](https://github.com/huggingface/hf-serve/blob/main/src/hf_serve/compatibility/backwards.py).

## Supported tasks

Choose a task that matches your model and the output you need. For example, use `feature-extraction` to return embeddings or `sentence-similarity` to compare a sentence with a list of candidates.

| Use case | Example `TASK` values |
|---|---|
| Text and multimodal generation | `text-generation`, `image-text-to-text` |
| Embeddings and ranking | `feature-extraction`, `sentence-similarity`, `text-ranking` |
| Text classification | `text-classification`, `token-classification`, `zero-shot-classification` |
| Computer vision | `image-classification`, `object-detection`, `image-segmentation` |
| Image generation | `text-to-image` |
| Audio and speech | `automatic-speech-recognition`, `audio-classification`, `voice-activity-detection` |
| Document understanding | `table-question-answering` |

The [full hf-serve task list](https://github.com/huggingface/hf-serve/blob/main/src/hf_serve/types/task.py) covers the latest server version. Task availability depends on the version bundled in your DLC, the model, and the accelerator.

## Run locally in SageMaker mode

To test sentence similarity before deploying, run hf-serve locally with [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2). This example runs on CPU and requires [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/huggingface/hf-serve.git
cd hf-serve
uv sync --frozen --python 3.12 --extra cpu
uv run --no-sync hf-serve \
    --cloud sagemaker \
    --model-id sentence-transformers/all-MiniLM-L6-v2 \
    --task sentence-similarity \
    --device cpu \
    --dtype float32 \
    --host 127.0.0.1
```

Once the model has loaded, check the server from another terminal. A healthy server returns `{"status":"ok"}`.

```bash
curl http://127.0.0.1:8080/ping
```

Send a reference sentence and two candidates to the same server.

```bash
curl http://127.0.0.1:8080/invocations \
    -H 'Content-Type: application/json' \
    -d '{
      "inputs": {
        "source_sentence": "The parcel arrives tomorrow.",
        "sentences": ["Delivery is scheduled for tomorrow.", "The store closes at six."]
      }
    }'
```

The first row of `similarities` contains one score per candidate, in request order. A higher score means a closer match. Each task has its own [request and response schema](https://github.com/huggingface/hf-serve/tree/main/src/hf_serve/tasks).

## Configure the server

Pass options at startup or set the corresponding environment variables in a container that runs hf-serve. For a SageMaker endpoint, use port `8080` and the default bind address `0.0.0.0`.

| CLI option | Environment variable | Purpose |
|---|---|---|
| `--cloud` | `CLOUD` | Set to `sagemaker` to enable `/ping` and `/invocations`. |
| `--task` | `TASK` | Select a [supported task](#supported-tasks). |
| `--model-id` | `MODEL_ID` | Load a model from the Hugging Face Hub. |
| `--revision` | `REVISION` | Select a Hub branch, tag, or commit for the model. |
| `--model-dir` | `MODEL_DIR` | Load local model files, for example from `/opt/ml/model` on SageMaker. Takes precedence over `MODEL_ID`. |
| `--device` | `DEVICE` | Use `auto` for device detection or select a backend such as `cpu`, `cuda`, or `neuron`. |
| `--dtype` | `DTYPE` | Select the model precision, such as `float32` or `bfloat16`. |

For GPU and Trainium installation options, see the [hf-serve installation guide](https://github.com/huggingface/hf-serve#installation).

## Invoke a SageMaker endpoint

SageMaker sends health checks to `GET /ping` and inference requests to `POST /invocations`. For the sentence similarity example, hf-serve routes those requests to `/health` and `/predict`.

If you have deployed the same model and task on SageMaker, replace `your-endpoint-name` with the endpoint name and run this example in its AWS region.

```python
import json

import boto3

runtime = boto3.client("sagemaker-runtime")
response = runtime.invoke_endpoint(
    EndpointName="your-endpoint-name",
    ContentType="application/json",
    Body=json.dumps({
        "inputs": {
            "source_sentence": "The parcel arrives tomorrow.",
            "sentences": ["Delivery is scheduled for tomorrow.", "The store closes at six."],
        }
    }).encode(),
)
print(json.load(response["Body"])["similarities"][0])
```

For a model that supports chat completions, pass `CustomAttributes="route=/v1/chat/completions"` to `invoke_endpoint` and send a chat request body. This sets the `X-Amzn-SageMaker-Custom-Attributes` header. The [SageMaker routing middleware](https://github.com/huggingface/hf-serve/blob/main/src/hf_serve/compatibility/sagemaker.py) returns HTTP 400 if the selected task does not expose that route.
