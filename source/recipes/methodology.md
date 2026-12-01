# How deployments are benchmarked

An optimized deployment configuration records the settings used to serve one Hub model on one Amazon SageMaker AI instance type. Use these settings to reproduce a deployment, and the validation results and benchmarks to decide whether it suits your workload. Optimized does not mean best for every workload. For deployment steps, see [Deploy a model](./deploy-a-recipe).

## Reproduce a deployment

The configuration records:

- **Model**: the Hub model ID and the model revision passed to the container.
- **Container**: the Hugging Face Deep Learning Container (DLC) and serving engine version. An image digest identifies the exact image; a tag alone can change.
- **Instance**: the SageMaker instance type, for example `ml.g6e.xlarge` with one NVIDIA L40S GPU.
- **Engine settings**: the environment variables passed to the container. In the vLLM DLC, `SM_VLLM_TENSOR_PARALLEL_SIZE=4` becomes `--tensor-parallel-size 4`, and `SM_VLLM_MAX_MODEL_LEN` sets the context length.
- **Endpoint settings**: the inference AMI version, for example `al2023-ami-sagemaker-inference-gpu-4-1`, and the container startup health check timeout.

The guided CloudFormation deployment and the hf-aws command use the configuration shown on each model page. A digest-pinned image improves reproducibility, but matching the configuration does not guarantee identical performance.

On a model page, choose the instance first to set the hourly price, then choose a use case from the configurations available on that instance. The deployment commands, request examples, and cleanup instructions follow that selection. The baseline configuration is displayed as **Balanced**; explicit optimization objectives come from the published use-case metadata.

## Validation

Validation checks a small set of requests against the deployed endpoint:

- **Chat**: a chat completion request returns a well-formed answer.
- **Streaming**: the same request with `stream: true` returns the answer as server-sent events.
- **Tool calling**: for a request that defines a tool, the model returns a structured tool call.
- **Reasoning**: with reasoning turned on, the reasoning parser returns the reasoning separately from the final answer. A second request turns reasoning off and expects an answer without reasoning.
- **Image and video input**: the model describes an image or a short video, for models that accept them.

Checks run only for capabilities the model is expected to support. Chat must pass for a configuration to be listed. Validation results apply to the selected instance and use-case configuration.

A passed check shows that the tested request worked with these settings, not that every prompt or client will work. A failed check means you should not rely on that capability for this configuration. In particular, a tool-calling check does not establish reliability across a full agent workflow.

Requests to the OpenAI Responses API (`/v1/responses`) returned HTTP 404 through the SageMaker OpenAI-compatible route in our runs. Model pages omit this check. Use the chat completions API shown in [Deploy a model](./deploy-a-recipe).

## Benchmarks

Benchmarks use [`vllm bench serve`](https://docs.vllm.ai/en/latest/cli/bench/serve.html) against the endpoint's OpenAI-compatible route. Results include the SageMaker front end and the network between the benchmark client and the AWS region, not just the serving engine. Some configurations have no benchmark results.

These are text-generation workloads, including for models that accept images or video. They do not measure multimodal performance or answer quality. Input and output lengths are nominal: random prompts vary in length, and measured averages can differ.

| Workload on the model page | Concurrent requests | Input tokens | Output tokens | Use |
|---|---:|---:|---:|---|
| One user (`single-request`) | 1 | about 1,024 | about 2,048 | One request at a time; measures low-load generation speed |
| Long answers (`long-decode`) | 4 | about 1,024 | about 4,096 | Long answers, such as reports or code |
| Long prompts (`long-prefill`) | 4 | about 16,384 | about 128 | Long prompts with short answers, such as retrieval or questions about a document |
| 64 users (`concurrency`) | 64 | about 1,024 | about 256 | Many concurrent requests; measures throughput under load |
| Shared prompt prefix (`prefix`) | 32 | about 4,096 shared + 256 | about 128 | Requests sharing a long prefix, such as a system prompt; exercises prefix caching |
| Real conversations (`sharegpt`) | 256 | varies | varies | 1,000 real conversations from the ShareGPT dataset |

No workload uses more than 256 concurrent requests. Higher concurrency produced HTTP 429 responses in our runs. Those responses do not establish which layer rejected the requests or a general SageMaker concurrency limit.

### Compare configurations

The performance plot compares configurations on the same benchmark workload. Each point represents an instance and use-case configuration:

- Further right means higher total output throughput, in tokens per second.
- Higher up means lower median time to first token, in seconds. This measures how soon generation starts, not how long the full answer takes.
- Bubble area is proportional to the instance's hourly price in `us-east-1`.

Hover over or focus a point to inspect its measurements and workload. Select it to view that configuration's deployment instructions. A configuration without the required latency, throughput, or price measurements is not plotted; no measurements are estimated or borrowed from another configuration. A page with one measured configuration has one point, not a comparison against untested alternatives.

## How to read the metrics

- **Tokens/s per user**: 1,000 divided by the median time per output token (TPOT) in milliseconds. This describes generation speed after the first token, not the total request time. Higher is better.
- **Time to first token**: the median delay between sending a request and receiving the first token (TTFT). Prompt length and load affect it. Lower is better.
- **Total tokens/s**: output tokens per second summed over concurrent requests. Compare results for the same workload to understand throughput.
- **Cost per 1M output tokens**: the hourly instance price divided by the output tokens generated in one hour at the measured total tokens/s. This assumes continuous traffic at that throughput. Idle time increases the effective cost per token.

Choose a workload close to your expected prompt lengths and concurrency, and consider latency alongside throughput. These measurements describe the recorded run, not a performance guarantee.

Prices are SageMaker AI on-demand instance prices in `us-east-1` when the catalog was generated, even when validation ran elsewhere. They are not a complete application cost estimate. Prices vary by region and savings plan; check [Amazon SageMaker AI pricing](https://aws.amazon.com/sagemaker/ai/pricing/). `n/a` means the value was not measured.
