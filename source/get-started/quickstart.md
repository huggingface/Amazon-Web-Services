# Quickstart

Deploy [Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), a small public text-generation model, as an Amazon SageMaker AI real-time endpoint with [hf-aws](https://github.com/huggingface/hf-aws).

## Before you begin

- Install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) with Python 3.10 or later and configure your AWS credentials.
- Use an existing [SageMaker execution role](../tutorials/sagemaker-sdk/setup-sagemaker-sdk#execution-role). Your AWS identity needs permission to create endpoints and pass that role to SageMaker.
- Check that your account has SageMaker endpoint quota for `ml.g6e.xlarge` in `us-east-1`. Available capacity is separate from quota.

## Deploy from the terminal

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

For Python requests and streaming with an OpenAI client, see [Invoke the endpoint](../recipes/deploy-a-recipe#invoke-the-endpoint).

## Clean up

Delete the endpoint when you finish to stop serving compute charges:

```bash
hf aws deployments delete qwen3-4b-demo --region us-east-1 --wait
```

## Choose an optimized deployment

Browse [optimized deployments](../recipes/index) to choose hardware and engine settings for other models. Compare instance prices, validation checks, and available benchmarks for your workload. The [deployment guide](../recipes/deploy-a-recipe) also offers a guided AWS console path.

## Deploy from a Hub model page

The **Deploy** button on a Hugging Face model page opens the **Deploy on AWS** modal:

<div class="flex justify-center my-6">
  <img class="rounded-xl border border-gray-200 dark:border-gray-800" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/hub-deploy-aws-modal.png"
     alt="The Deploy on AWS modal on a Hugging Face model page"
     width="640">
</div>

- **JumpStart**: eligible models link to a preconfigured deployment in SageMaker AI Studio. Review the instance type, instance count, and endpoint name before deploying. See the [JumpStart quickstart](../tutorials/jumpstart/jumpstart-quickstart).
- **SageMaker Python SDK**: copy a deployment snippet and adjust the model, instance, or container settings for your workload. See the [SDK quickstart](../tutorials/sagemaker-sdk/sagemaker-sdk-quickstart).
