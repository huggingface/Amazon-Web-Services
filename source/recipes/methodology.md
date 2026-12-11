# How deployments are benchmarked

Benchmarks help you choose a deployment that balances response speed, capacity, and cost for your application.

We check that the deployed model can answer requests, then run text-generation workloads ranging from a single conversation to many concurrent users, including long prompts and long answers. Measurements include the SageMaker endpoint and the network, so they reflect more than the model's generation speed alone. Capability checks cover sample requests, not every prompt or a complete agent workflow.

## Use cases

Choose the use case that best reflects what your application needs from the endpoint. The same model on the same instance can give different results depending on prompt length, how many requests arrive together, and how quickly users need a response.

### General purpose

Use this as a starting point for mixed traffic, such as an assistant that handles quick questions, summaries, and longer drafts. The benchmark balances response speed with the number of requests the endpoint can serve. Look at both time to first token and total output to see what the instance delivers at the tested load.

### Low latency

Choose this for live chat, copilots, or any application where someone is waiting for a reply. The benchmark emphasizes how quickly the first token arrives and how steadily the rest of the answer streams. A fast median can still hide occasional stalls, so this workload also considers slower requests and longer pauses between tokens.

### Maximum throughput

Choose this when finishing a batch or serving many simultaneous requests matters more than how fast any one reply starts. Examples include generating product descriptions or processing a queue of documents overnight. The key figure is total output tokens per second across all requests. An instance can produce more tokens overall while each request waits longer for its first token.

### Long context

Choose this when requests include long documents, transcripts, or conversation histories. The model has more input to process before it can start answering, so time to first token can be much higher than for short prompts. Use this result to size a workload with long inputs. The benchmark measures serving performance, not whether the model can recall a detail from the input or how well it answers.

## How to read the metrics

- **Median time to first token**: half of the requests started streaming within this time. Lower is better for interactive applications.
- **Total output**: the combined number of output tokens per second across all concurrent requests.
- **Concurrent requests**: the number of requests the benchmark ran at the same time. Each recipe shows one measured load for the selected use case and instance.

Workload-specific results use the benchmark's reported operating point. The latency targets, where applicable, also account for slow requests and long gaps between streamed tokens, so a low median time to first token does not mean the run met those targets. The **Standard benchmark** shows the single-request result when workload-specific results aren't available.

These benchmarks measure text-generation performance, not answer quality or image and video processing. Prompt length and traffic affect results, so use the measurements as a starting point for testing your own workload. Missing values mean a measurement is unavailable.

Prices use SageMaker AI on-demand rates in `us-east-1`, not your application's full running cost. Check [SageMaker AI pricing](https://aws.amazon.com/sagemaker/ai/pricing/) for your region.
