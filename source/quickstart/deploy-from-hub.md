# Deploy a model from the Hub

You can deploy a model from the Hugging Face Hub to Amazon SageMaker AI without writing any code. In this quickstart, you'll choose a model, deploy it to a real-time endpoint in your AWS account, and send your first request.

## Before you begin

- Sign in to an AWS account with access to SageMaker Studio and permission to create and delete endpoints.
- Check your [SageMaker endpoint quota](https://console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) for the instance type and AWS Region you plan to use.

## Choose a model

Open a model from the [Amazon SageMaker AI collection of models on the Hub](https://huggingface.co/models?other=deploy:sagemaker&sort=trending), such as [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B). On the model page, select **Deploy** → **Amazon SageMaker AI**.

<div class="flex justify-center my-6">
  <img class="rounded-xl border border-gray-200 dark:border-gray-800" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/hub-deploy-aws-modal.png"
     alt="Amazon SageMaker AI deployment options on a Hugging Face model page"
     width="640">
</div>

## Deploy with Amazon SageMaker AI

> [!NOTE]
> Deployment time depends on the model and instance type. You incur charges while the endpoint is running, even when it receives no requests. [Delete the endpoint](#clean-up) when you're done to stop these charges.

1. On the **SageMaker AI** tab, select **Deploy on SageMaker AI**. The AWS console opens with your model selected.
2. Review the instance type, instance count, and endpoint name, then select **Deploy**.

## Send your first request

Once the endpoint is in service, open it under **Endpoints** in SageMaker Studio. On the [**Test inference** tab](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-test-endpoints.html), select **Test the sample request** to see the model's response.

## Clean up

In the SageMaker AI console, open **Inference** → **Endpoints**, select your endpoint, and [delete it](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-delete-resources.html) to stop compute charges.

## Other deployment options

From the same Hub dialog, you can also choose:

- **Customize and Deploy on SageMaker AI** to adjust the deployment settings in AWS.
- **SageMaker SDK** to copy a Python deployment example for your model.
- **AWS Inferentia & Trainium** to explore deployment on AWS accelerators.

## Next steps

- [Deploy a model with the HF CLI](./deploy-from-cli)
- [Explore optimized deployments](../optimized-deployments/overview)
- [Deploy with the SageMaker Python SDK](../tutorials/sagemaker-sdk/sagemaker-sdk-quickstart)
- [Run models on AWS Trainium](../neuron/trainium)
