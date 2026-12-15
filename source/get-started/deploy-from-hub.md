# Deploy a model from the Hub

Choose a model on the [Hugging Face Hub](https://huggingface.co/models). On the model page, select **Deploy** and choose **Amazon SageMaker AI** to see the available deployment options.

<div class="flex justify-center my-6">
  <img class="rounded-xl border border-gray-200 dark:border-gray-800" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/hub-deploy-aws-modal.png"
     alt="Amazon SageMaker AI deployment options on a Hugging Face model page"
     width="640">
</div>

## Deploy with SageMaker JumpStart

For eligible models, open the **SageMaker AI** tab and select **Deploy on SageMaker AI**. In SageMaker Studio, review the instance type, instance count, and endpoint name before selecting **Deploy**. Follow the [JumpStart quickstart](../tutorials/jumpstart/jumpstart-quickstart) to test and delete the endpoint.

## Deploy with the SageMaker Python SDK

Copy the code snippet from the **SageMaker SDK** tab into your Python environment and adjust the instance or container settings for your workload. The [SageMaker SDK overview](../tutorials/sagemaker-sdk/sagemaker-sdk-quickstart) shows how to deploy a model, send a request, and delete the endpoint.
