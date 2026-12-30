# Deploy a model with the HF CLI

With the Hugging Face CLI, you can deploy a model from the Hub directly to Amazon SageMaker AI in a single command. The CLI automatically selects an optimized inference configuration for your model.

In this quickstart, you'll deploy [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507) as a real-time endpoint, send your first request, and delete the endpoint.

## Before you begin

- [Configure your AWS credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html) and verify your identity with `aws sts get-caller-identity`.
- Find your SageMaker execution role in [IAM Roles](https://console.aws.amazon.com/iam/home#/roles) or [create one](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html). You need permission to pass it to SageMaker and create endpoints.
- In [Service Quotas](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas), check your `ml.g6e.xlarge` endpoint quota in `us-east-1`. You need quota for one instance. Request an increase if needed.

## Install the HF CLI and hf-aws

Use Python 3.10 or later to install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) and the [hf-aws extension](../cli/overview).

```bash
pip install -U huggingface_hub
hf extensions install huggingface/hf-aws
```

## Deploy your model

> [!NOTE]
> Deployment can take **10 to 30 minutes**. You incur charges while the endpoint is running, even when it receives no requests. [Delete the endpoint](#clean-up) when you're done to stop these charges.

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your existing execution role name, then run:

```bash
hf aws deploy Qwen/Qwen3-4B-Instruct-2507 \
    --instance-type ml.g6e.xlarge \
    --name qwen3-4b-demo \
    --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

The command waits for the endpoint to reach `InService`.

## Send a request

```bash
hf aws deployments invoke qwen3-4b-demo \
    --region us-east-1 --input "Explain what a language model is in two sentences."
```

## Clean up

Delete the endpoint when you finish to stop serving compute charges:

```bash
hf aws deployments delete qwen3-4b-demo --region us-east-1 --wait
```

## Customize your deployment

This example uses `--instance-type` to limit the CLI's choice to `ml.g6e.xlarge`. To choose a specific configuration, compare cost and performance in the [optimized deployments catalog](../optimized-deployments/model-catalog). Each configuration includes a deployment command with the configuration filled in.

## Next steps

- [Explore optimized deployments](../optimized-deployments/overview)
- [Invoke your endpoint with the OpenAI SDK](../optimized-deployments/deploy-a-model#invoke-the-endpoint)
- [Manage endpoints with hf-aws](../cli/deploy#manage-an-endpoint)
- [Deploy a model from the Hub](./deploy-from-hub)
