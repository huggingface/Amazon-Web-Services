# How deployments are benchmarked

Benchmarks help you choose a deployment that balances response speed, capacity, and cost for your application.

We check that the deployed model can answer requests, then run text-generation workloads ranging from a single conversation to many concurrent users, including long prompts and long answers. Measurements include the SageMaker endpoint and the network, so they reflect more than the model's generation speed alone. Capability checks cover sample requests, not every prompt or a complete agent workflow.

## How to read the metrics

- **Median time to first token**: half of the requests started streaming within this time. Lower is better for interactive applications.
- **Total output**: the combined number of output tokens per second across all concurrent requests.
- **Concurrent requests**: the number of requests the benchmark ran at the same time. Each recipe shows one measured load for the selected use case and instance.

Workload-specific results use the benchmark's reported operating point. The latency targets, where applicable, also account for slow requests and long gaps between streamed tokens, so a low median time to first token does not mean the run met those targets. The **Standard benchmark** shows the single-request result when workload-specific results aren't available.

These benchmarks measure text-generation performance, not answer quality or image and video processing. Prompt length and traffic affect results, so use the measurements as a starting point for testing your own workload. Missing values mean a measurement is unavailable.

Prices use SageMaker AI on-demand rates in `us-east-1`, not your application's full running cost. Check [SageMaker AI pricing](https://aws.amazon.com/sagemaker/ai/pricing/) for your region.
