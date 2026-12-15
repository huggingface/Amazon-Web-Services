# Deploy a model with the HF CLI

Deploy [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), a small public text-generation model, as an Amazon SageMaker AI real-time endpoint with [hf-aws](../agents/hf-aws).

## Before you begin

- Install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) with Python 3.10 or later and configure your AWS credentials.
- Use an existing [SageMaker execution role](../tutorials/sagemaker-sdk/setup-sagemaker-sdk#execution-role). Your AWS identity needs permission to create endpoints and pass that role to SageMaker.
- Check that your account has SageMaker endpoint quota for `ml.g6e.xlarge` in `us-east-1`. Available capacity is separate from quota.

## Deploy from the terminal

By default, `hf aws deploy` selects an optimized deployment for your model. The example below uses `--instance-type` to limit the choice to `ml.g6e.xlarge`. To select a specific deployment, use `--recipe` with its recipe ID.

Browse the [optimized deployments catalog](../optimized-deployments/overview) to compare cost and performance for your model. Each configuration includes a CLI command with the recipe ID filled in.

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your existing execution role name, then run:

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3-4B-Instruct-2507 \
    --instance-type ml.g6e.xlarge \
    --name qwen3-4b-demo \
    --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

The command waits for the endpoint to reach `InService`. Provisioning can take 10 to 30 minutes. The endpoint incurs charges while it runs, even without requests.

## Send a request

```bash
hf aws deployments invoke qwen3-4b-demo \
    --region us-east-1 --input "Explain what a language model is in two sentences."
```

For Python requests and streaming with an OpenAI client, see [Invoke the endpoint](../optimized-deployments/deploy-a-model#invoke-the-endpoint).

## Clean up

Delete the endpoint when you finish to stop serving compute charges:

```bash
hf aws deployments delete qwen3-4b-demo --region us-east-1 --wait
```

## Deploy from a Hub model page

You can also [deploy a model from the Hub](./deploy-from-hub) with SageMaker JumpStart or the SageMaker Python SDK.
