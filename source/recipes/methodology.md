# How deployments are benchmarked

Benchmarks help you choose a deployment that balances response speed, capacity, and cost for your application.

We check that the deployed model can answer requests, then run text-generation workloads ranging from a single conversation to many concurrent users, including long prompts and long answers. Measurements include the SageMaker endpoint and the network, so they reflect more than the model's generation speed alone. Capability checks cover sample requests, not every prompt or a complete agent workflow.

## How to read the metrics

- **Tokens/s per user**: how quickly an answer is generated after the first token. Higher is better, especially for long answers.
- **Time to first token**: the median wait before an answer starts appearing. Lower is better for interactive applications.
- **Total tokens/s**: the combined output across concurrent requests. Higher throughput means more capacity to serve users at once.
- **Cost per 1M output tokens**: an estimate based on the instance price and measured throughput. It assumes continuous traffic; idle time increases the effective cost per token.

In the performance plot, points further right have higher throughput, and points higher up have lower time to first token. Larger points represent more expensive instances. Choose a benchmark workload close to your application's traffic before comparing configurations.

These benchmarks measure text-generation performance, not answer quality or image and video processing. Prompt length and traffic affect results, so use the measurements as a starting point for testing your own workload. Missing values mean a measurement is unavailable.

Prices use SageMaker AI on-demand rates in `us-east-1`, not your application's full running cost. Check [SageMaker AI pricing](https://aws.amazon.com/sagemaker/ai/pricing/) for your region.
