# Deploy and manage models

Use [hf-aws](./overview#install) to compare deployment configurations, preview your choice, and manage a SageMaker AI endpoint. This guide uses [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) in `us-east-1`. For a smaller model, try the [CLI quickstart](../quickstart/deploy-from-cli).

## Compare configurations

An optimized deployment, or recipe, combines an instance type, a container, and inference settings. List recipes by cost per million output tokens for the same benchmark workload.

```bash
MODEL=deepseek-ai/DeepSeek-V4.1-Flash-1017
hf aws recipes list --model-id "$MODEL" --benchmark-suite concurrency --order-by cost
```

Recipes without a cost measurement appear last. Use `--order-by hourly-cost` to compare instance prices instead.

By default, the CLI selects the primary recipe when available. If the model has no recipes, the CLI can generate a configuration using model metadata and memory estimates. Use `--instance-type` to specify hardware or `--recipe` to select an exact configuration.

## Preview your deployment

This example uses a benchmarked vLLM recipe on one `ml.g7e.24xlarge` instance. Check your regional endpoint quota and inspect the configuration before creating resources.

```bash
RECIPE=g7e-24xlarge-vllm-tp4-9e7c994fa3
hf aws quota --instance-type ml.g7e.24xlarge --region us-east-1
hf aws deploy "$MODEL" --recipe "$RECIPE" --region us-east-1 --inspect
```

Quota shows your account limit. Available capacity can vary. Replace `--inspect` with `--dry-run` for a JSON plan or `--print-code > deploy.py` to export a Python script.

## Deploy your model

> [!NOTE]
> SageMaker charges for the running instance even when idle. Review the hourly price before deploying and [delete the endpoint](#clean-up) when you're done.

In the same terminal, replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your [execution role name](../quickstart/deploy-from-cli#before-you-begin).

```bash
hf aws deploy "$MODEL" --recipe "$RECIPE" \
    --name deepseek-demo --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

The command waits until the endpoint reaches `InService`.

## Invoke your endpoint

```bash
hf aws deployments invoke deepseek-demo --region us-east-1 \
    --input "Explain continuous batching in two sentences."
```

## Manage an endpoint

List endpoints in your Region, check the deployment status, or read recent logs.

```bash
hf aws deployments list --region us-east-1
hf aws deployments status deepseek-demo --region us-east-1
hf aws deployments logs deepseek-demo --region us-east-1 --tail 20
```

Use `hf aws deployments --help` for additional commands, including `describe`, `wait`, and `scale`.

## Clean up

```bash
hf aws deployments delete deepseek-demo --region us-east-1 --wait
```

## Next steps

- [Compare optimized deployments](../optimized-deployments/model-catalog)
- [Invoke an endpoint with the OpenAI SDK](../optimized-deployments/deploy-a-model#invoke-the-endpoint)
- [Connect your coding agent](./agents)
- [Use the CLI skill](./skills)
