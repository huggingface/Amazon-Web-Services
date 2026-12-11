# How deployments are benchmarked

Benchmarks help you choose a deployment that balances response speed, capacity, and cost for your application.

We check that the deployed model can answer requests, then run text-generation workloads ranging from a single conversation to many concurrent users, including long prompts and long answers. Measurements include the SageMaker endpoint and the network, so they reflect more than the model's generation speed alone. Capability checks cover sample requests, not every prompt or a complete agent workflow.

## Use cases

- **General purpose**: mixed traffic where both response speed and the number of requests the endpoint can serve matter.
- **Low latency**: interactive workloads such as chat and copilots. The benchmark prioritizes a short wait for the first token and smooth streaming, including for slower requests.
- **Maximum throughput**: bulk jobs or many simultaneous requests. The benchmark prioritizes total output tokens per second across all requests, even if each reply takes longer to start.
- **Long context**: long prompts such as documents, transcripts, or extended chat histories. The benchmark measures performance when the model has substantially more input to process before it can start answering.

## How to read the metrics

- **Median time to first token**: half of the requests started streaming within this time. Lower is better for interactive applications.
- **Total output**: the combined number of output tokens per second across all concurrent requests.
- **Concurrent requests**: the number of requests the benchmark ran at the same time. Each recipe shows one measured load for the selected use case and instance.

Workload-specific results use the benchmark's reported operating point. The latency targets, where applicable, also account for slow requests and long gaps between streamed tokens, so a low median time to first token does not mean the run met those targets. The **Standard benchmark** shows the single-request result when workload-specific results aren't available.

These benchmarks measure text-generation performance, not answer quality or image and video processing. Prompt length and traffic affect results, so use the measurements as a starting point for testing your own workload. Missing values mean a measurement is unavailable.

Prices use SageMaker AI on-demand rates in `us-east-1`, not your application's full running cost. Check [SageMaker AI pricing](https://aws.amazon.com/sagemaker/ai/pricing/) for your region.
