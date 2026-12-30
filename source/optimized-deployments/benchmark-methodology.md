# Benchmark methodology

Use the benchmarks on each model page to compare response time, throughput, and hourly cost across Amazon SageMaker AI instances.

## Use cases

Choose the workload closest to your application. Token ranges are per request.

<!-- GENERATED WORKLOADS -->

| Use case | Input tokens | Output tokens | Tested concurrency |
|---|---:|---:|---:|
| General purpose | 256–6,144 | 32–768 | 2–64 |
| Low latency | 64–1,536 | 16–384 | 1–32 |
| Maximum throughput | 64–2,048 | 256–2,048 | 16–256 |
| Long context | 16,384–32,000 | 64–512 | 1–8 |

<!-- END WORKLOADS -->

## How to read the metrics

| Metric | What it means |
|---|---|
| **First token** | Median time from sending a request to receiving the first token, in seconds. |
| **Total output** | Output tokens per second across all requests combined. |
| **Concurrency** | Number of simultaneous requests for the result shown in that row. |
| **Price/h** | Hourly instance price in USD in `us-east-1`. |

**Tested concurrency** shows the range of loads tested. For example, a benchmark might test 2–64 simultaneous requests and report results at 8. Check each row's **Concurrency** before comparing instances.

## How benchmarks are run

For each use case, [GuideLLM](https://github.com/vllm-project/guidellm) sends text generation requests to the endpoint at several concurrency levels. The benchmark excludes loads with too few successful requests.

Among the loads that meet the workload's targets, the benchmark selects the one with the highest **requests per second**. This can differ from the load with the highest **Total output**. The model page can also show a result when no load meets all targets.

When use case results are unavailable, **Standard benchmark** shows the single-request measurement, if available.

> [!NOTE]
> These benchmarks measure text generation speed. Test your own prompts and traffic patterns to assess performance and answer quality.

## Next steps

- [Explore the model catalog](./model-catalog)
- [Deploy a model](./deploy-a-model)
- [Explore benchmark results in the SageMaker Recipe Explorer](https://huggingface.co/spaces/huggingface/sagemaker-recipe-explorer)
