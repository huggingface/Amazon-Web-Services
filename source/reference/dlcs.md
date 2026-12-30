# Deep Learning Containers

Hugging Face and AWS maintain Deep Learning Containers (DLCs) for training and serving models on Amazon SageMaker AI. Each Docker image includes the libraries or inference engine you need for a specific workload.

The images are available in Amazon Elastic Container Registry (ECR). Hugging Face DLCs are open source and licensed under Apache 2.0.

## Available DLCs

Expand a row to copy an image URI for your hardware and AWS Region.

<div id="container-images" class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center bg-gray-50 dark:bg-gray-900 rounded-t-xl px-2 py-3 text-center text-xs font-semibold">
<span class="text-left pl-5">Container</span>
<span class="hidden sm:block text-left">Use case</span>
<span>CPU</span><span>GPU</span><span>Trainium</span>
</div>

<details id="transformers" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>Transformers</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">Training and fine-tuning</span>
<span class="text-center" role="img" aria-label="CPU unsupported">❌</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium supported">✅</span>
</summary>
<div class="px-4 pb-2">

Use the TRL CLI to fine-tune models on one or more GPUs. Pass the image URI as `training_image` when you [create a SageMaker `ModelTrainer`](../tutorials/sagemaker-sdk/training-sagemaker-sdk#create-a-modeltrainer).

**GPU** · 5.13.1 · `us-east-1`

```text
763104351884.dkr.ecr.us-east-1.amazonaws.com/huggingface-pytorch-training:2.11.0-transformers5.13.1-cu130-amzn2023
```

**[AWS Trainium](https://github.com/aws/deep-learning-containers/releases/tag/v1.0-hf-5.22.2-pt-2.14.0-tr-neuronx-sdk2.33.0-py314)** · 5.22.2 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-pytorch-training-neuronx:2.14.0-transformers5.22.2-neuronx-py314-sdk2.33.0-ubuntu26.04
```

</div>
</details>

<details id="transformers-inference" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>Transformers</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">General inference</span>
<span class="text-center" role="img" aria-label="CPU supported">✅</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium supported">✅</span>
</summary>
<div class="px-4 pb-2">

The AWS Trainium image uses [hf-serve](./hf-serve) to run [supported inference tasks](./hf-serve#supported-tasks).

**CPU** · 4.51.3 · `us-east-1`

```text
763104351884.dkr.ecr.us-east-1.amazonaws.com/huggingface-pytorch-inference:2.6.0-transformers4.51.3-cpu-py312-ubuntu22.04
```

**GPU** · 4.51.3 · `us-east-1`

```text
763104351884.dkr.ecr.us-east-1.amazonaws.com/huggingface-pytorch-inference:2.6.0-transformers4.51.3-gpu-py312-cu124-ubuntu22.04
```

**[AWS Trainium](https://github.com/aws/deep-learning-containers/releases/tag/v1.0-hf-5.22.2-pt-2.14.0-inf-neuronx-sdk2.33.0-py314)** · 5.22.2 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-pytorch-inference-neuronx:2.14.0-transformers5.22.2-neuronx-py314-sdk2.33.0-ubuntu26.04
```

</div>
</details>

<details id="vllm" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>vLLM</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">Text generation</span>
<span class="text-center" role="img" aria-label="CPU unsupported">❌</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium supported">✅</span>
</summary>
<div class="px-4 pb-2">

Serve text generation models with an OpenAI-compatible API and load weights directly from Amazon S3.

**GPU** · 0.34.0 · `us-east-1`

```text
763104351884.dkr.ecr.us-east-1.amazonaws.com/huggingface-vllm:0.34.0-transformers5.19.0-gpu-py312-cu130-ubuntu24.04
```

**[AWS Trainium](https://github.com/aws-neuron/deep-learning-containers#vllm-inference-neuronx)** · 0.32.0.1.3.0 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/pytorch-inference-vllm-neuronx:0.32.0.1.3.0-neuronx-py314-sdk2.34.0-ubuntu26.04
```

</div>
</details>

<details id="vllm-omni" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>vLLM Omni</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">Multimodal generation</span>
<span class="text-center" role="img" aria-label="CPU unsupported">❌</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium supported">✅</span>
</summary>
<div class="px-4 pb-2">

**GPU** · 0.20.0 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-vllm-omni:0.20.0-transformers5.8.1-gpu-py312-cu130-amzn2023
```

**[AWS Trainium](https://github.com/aws-neuron/deep-learning-containers#vllm-omni-inference-neuronx)** · 0.32.0.0.3.0 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/pytorch-inference-vllm-omni-neuronx:0.32.0.0.3.0-neuronx-py313-sdk2.34.0-ubuntu26.04
```

</div>
</details>

<details id="sglang" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>SGLang</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">Text generation</span>
<span class="text-center" role="img" aria-label="CPU unsupported">❌</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium unsupported">❌</span>
</summary>
<div class="px-4 pb-2">

Serve models on GPUs with an OpenAI-compatible API.

**GPU** · 0.5.12 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-sglang:0.5.12-transformers5.6.0-gpu-py312-cu130-ubuntu24.04
```

</div>
</details>

<details id="llamacpp" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>llama.cpp</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">GGUF inference</span>
<span class="text-center" role="img" aria-label="CPU supported">✅</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium unsupported">❌</span>
</summary>
<div class="px-4 pb-2">

Run GGUF models on CPUs or GPUs.

**GPU** · b9522 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-llama.cpp:b9522-gpu-cu130-ubuntu24.04
```

**CPU** · b9522 · `us-west-2`

```text
763104351884.dkr.ecr.us-west-2.amazonaws.com/huggingface-llama.cpp:b9522-cpu-ubuntu24.04
```

</div>
</details>

<details id="text-embeddings-inference" style="contain: inline-size" class="group scroll-mt-24 border-t border-gray-200 dark:border-gray-800">
<summary class="grid grid-cols-[minmax(0,1fr)_12%_12%_21%] sm:grid-cols-[28%_minmax(0,1fr)_10%_10%_16%] items-center cursor-pointer list-none px-2 py-3 text-sm hover:bg-gray-50 dark:hover:bg-gray-900 group-open:bg-blue-50 dark:group-open:bg-blue-950">
<span class="flex items-center font-semibold"><span aria-hidden="true" class="inline-block w-5 shrink-0 text-center group-open:rotate-90">▸</span>TEI</span>
<span class="col-start-1 row-start-2 pl-5 text-xs text-gray-500 sm:col-auto sm:row-auto sm:pl-0 sm:text-sm dark:text-gray-400">Embeddings and reranking</span>
<span class="text-center" role="img" aria-label="CPU supported">✅</span>
<span class="text-center" role="img" aria-label="GPU supported">✅</span>
<span class="text-center" role="img" aria-label="Trainium unsupported">❌</span>
</summary>
<div class="px-4 pb-2">

Serve embedding, reranking, and sequence classification models.

**CPU** · 1.9.3 · `us-east-1`

```text
683313688378.dkr.ecr.us-east-1.amazonaws.com/tei-cpu:2.0.1-tei1.9.3-cpu-py310-ubuntu24.04
```

**GPU** · 1.9.3 · `us-east-1`

```text
683313688378.dkr.ecr.us-east-1.amazonaws.com/tei:2.0.1-tei1.9.3-gpu-py310-cu129-ubuntu24.04
```

</div>
</details>

For other Regions and versions, see the [AWS image catalog](https://aws.github.io/deep-learning-containers/reference/available_images/#hugging-face) or [retrieve an image URI with the SageMaker SDK](#retrieve-an-image-uri).

## Retrieve an image URI

> [!NOTE]
> Update the SageMaker SDK to get support for the latest DLCs. Newly published images may appear in the [AWS image catalog](https://aws.github.io/deep-learning-containers/reference/available_images/#hugging-face) before the SDK supports them.

Use the SageMaker SDK to look up an image for your Region and instance type. This example retrieves a vLLM inference image.

```python
!pip install --upgrade sagemaker

from sagemaker.core import image_uris

AVAILABLE_FRAMEWORKS = [
    "huggingface",
    "huggingface-tei",
    "huggingface-llamacpp",
    "huggingface-vllm",
    "huggingface-vllm-omni",
    "huggingface-sglang",
]

# use image_scope="training" for training containers
image_uris.retrieve(
    "huggingface-vllm",
    region="us-east-1",
    image_scope="inference",
    instance_type="ml.g5.2xlarge",
)
```

### Select a container automatically

The SageMaker SDK's `ModelBuilder` automatically selects a default container for your model.

```python
!pip install --upgrade sagemaker

from sagemaker.serve import ModelBuilder

builder = ModelBuilder(
    model="google/gemma-4-E2B-it",
    instance_type="ml.g5.2xlarge",
    role_arn=role,
)
```

Compare the selected image URI with the [container images](#container-images) above to check that it matches your workload.

## Next steps

- [Train a model with the SageMaker SDK](../tutorials/sagemaker-sdk/training-sagemaker-sdk)
- [Deploy a model with the SageMaker SDK](../tutorials/sagemaker-sdk/deploy-sagemaker-sdk)
- [Explore optimized deployments](../optimized-deployments/overview)
- [Ask a question on the community forum](https://discuss.huggingface.co/c/sagemaker/17)
