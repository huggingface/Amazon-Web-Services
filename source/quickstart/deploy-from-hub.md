# Deploy a model from the Hub

Choose a model on the [Hugging Face Hub](https://huggingface.co/models). To see only models in the SageMaker JumpStart catalog, use the [Amazon SageMaker AI filter](https://huggingface.co/models?other=deploy:sagemaker&sort=trending).

On the model page, select **Deploy** and choose **Amazon SageMaker AI** to see the available deployment options.

<div class="flex justify-center my-6">
  <img class="rounded-xl border border-gray-200 dark:border-gray-800" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/hub-deploy-aws-modal.png"
     alt="Amazon SageMaker AI deployment options on a Hugging Face model page"
     width="640">
</div>

## Deploy with SageMaker JumpStart

On the **SageMaker AI** tab, select **Deploy on SageMaker AI**. The AWS console opens the SageMaker Studio deployment page with your model already selected.

Review the instance type, instance count, and endpoint name, then select **Deploy**. When the endpoint is in service, send a test request in Studio. Delete the endpoint when you finish to stop compute charges.

## Deploy with the SageMaker Python SDK

Copy the code snippet from the **SageMaker SDK** tab into your Python environment and adjust the instance or container settings for your workload. The [SageMaker SDK overview](../tutorials/sagemaker-sdk/sagemaker-sdk-quickstart) shows how to deploy a model, send a request, and delete the endpoint.

## Deploy from the terminal

You can also [deploy a model with the HF CLI](./deploy-from-cli) using its Hub model ID.
