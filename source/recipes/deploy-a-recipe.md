# Deploy a model

Deploy a model from the [optimized deployments catalog](./index) as an Amazon SageMaker AI real-time endpoint, send it requests, and clean up when you're done. Choose how you want to deploy:

- **AWS console**: a guided deployment through the CloudFormation UI, with the configuration already filled in.
- **Hugging Face CLI**: deploy and manage your endpoint from the terminal with [hf-aws](https://github.com/huggingface/hf-aws).

## Prerequisites

- An AWS account with enough SageMaker endpoint quota for your chosen instance type in the deployment region. Check your quota in the [Service Quotas console](https://console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas).
- Permissions to create and manage SageMaker endpoints. The console path also needs CloudFormation permissions and can create a SageMaker execution role for you. For the CLI, use an existing [SageMaker execution role](../tutorials/sagemaker-sdk/setup-sagemaker-sdk#execution-role).
- For gated models, accept the model's access terms on the Hugging Face Hub and create a read-only [access token](https://huggingface.co/settings/tokens).

> [!WARNING]
> The token ends up in the environment of the SageMaker model, where anyone in the AWS account with the `sagemaker:DescribeModel` permission can read it. CloudFormation hides it in the stack parameters, but not in the model. Use a [fine-grained token](https://huggingface.co/docs/hub/security-tokens) with read access only.

## Create the endpoint

<div class="my-6 rounded-lg border border-gray-200 p-4 dark:border-gray-800">

<hfoptions id="deploy">
<hfoption id="AWS console">

1. Open a model page in the catalog. Choose a use case, then an instance based on its hourly price. Review the measured results and select **Deploy on SageMaker**. Sign in to the AWS console if prompted.
2. In CloudFormation, review the deployment settings and parameters:
   - **EndpointName**: a name for your endpoint.
   - **ExecutionRoleArn**: leave it empty to let CloudFormation create a role, or provide an existing SageMaker execution role.
   - **HuggingFaceToken**: your Hugging Face access token for a gated model. Leave it empty for public models that don't require authentication.
3. Select **I acknowledge that AWS CloudFormation might create IAM resources** and choose **Create stack**.

The stack reaches `CREATE_COMPLETE` when the endpoint is `InService`, usually after 10 to 30 minutes. The **Outputs** tab of the stack shows the endpoint name and its OpenAI-compatible URL.

</hfoption>
<hfoption id="Hugging Face CLI">

Install [the Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli), then add the hf-aws extension:

```bash
hf extensions install huggingface/hf-aws
```

Use your configured AWS credentials, or pass `--profile` to select an AWS profile. For gated models, sign in with `hf auth login`.

On the model page, choose a use case, then an instance, and copy its CLI command. Add `--inspect` to review the configuration's container, engine settings, and benchmarks before deploying.

For example, deploy Qwen3-4B on `ml.g6e.xlarge` with the following command. Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your execution role name:

```bash
hf aws deploy Qwen/Qwen3-4B-Instruct-2507 \
    --instance-type ml.g6e.xlarge \
    --name qwen3-4b-instruct-2507-g6e-xlarge --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

The command waits until the endpoint is ready to serve requests.

</hfoption>
</hfoptions>

</div>

If you use AWS multi-session sign-in and the deploy button takes you back to sign-in, copy the template URL from the model page. In CloudFormation, choose **Create stack** > **With new resources (standard)**, select **Amazon S3 URL**, and paste it.

If deployment fails, check the endpoint status and logs in the SageMaker console. For a console deployment, the CloudFormation stack's **Events** tab also shows deployment errors.

## Invoke the endpoint

The optimized deployments in the catalog serve the OpenAI chat completions API. The examples below use Qwen3-4B; replace the model ID, endpoint name, and region with yours. Send a request with `invoke_endpoint`:

```python
import json

import boto3

# AWS region and name of the endpoint
region = "us-east-1"
endpoint_name = "qwen3-4b-instruct-2507-g6e-xlarge"

runtime = boto3.client("sagemaker-runtime", region_name=region)

response = runtime.invoke_endpoint(
    EndpointName=endpoint_name,
    ContentType="application/json",
    Body=json.dumps({
        "model": "Qwen/Qwen3-4B-Instruct-2507",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
        "max_tokens": 512,
    }),
)

print(json.loads(response["Body"].read())["choices"][0]["message"]["content"])
```

SageMaker also exposes an OpenAI-compatible route for each endpoint at `https://runtime.sagemaker.<region>.amazonaws.com/endpoints/<endpoint-name>/openai/v1`. It authenticates with a short-lived bearer token signed with your AWS credentials, which `generate_token` from the SageMaker Python SDK creates. With it, any OpenAI client works, including streaming. The route serves chat completions, not the Responses API:

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

# AWS region and name of the endpoint
region = "us-east-1"
endpoint_name = "qwen3-4b-instruct-2507-g6e-xlarge"

client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    # the token is valid for up to 12 hours
    api_key=generate_token(region=region),
)

stream = client.chat.completions.create(
    model="Qwen/Qwen3-4B-Instruct-2507",
    messages=[{"role": "user", "content": "What is the capital of France?"}],
    max_tokens=512,
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

## Clean up

An endpoint is billed for every hour it runs, even without traffic. Delete it when you are done:

<div class="my-6 rounded-lg border border-gray-200 p-4 dark:border-gray-800">

<hfoptions id="deploy">
<hfoption id="AWS console">

In the [CloudFormation console](https://console.aws.amazon.com/cloudformation/home), select the stack and choose **Delete**. Deleting the stack deletes the endpoint, the endpoint configuration, the model, and the role it created.

</hfoption>
<hfoption id="Hugging Face CLI">

Use the name and region of your endpoint:

```bash
hf aws deployments delete qwen3-4b-instruct-2507-g6e-xlarge --wait --region us-east-1
```

</hfoption>
</hfoptions>

</div>
