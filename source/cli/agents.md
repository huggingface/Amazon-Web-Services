# Connect your coding agent

Launch your coding agent with a model deployed on Amazon SageMaker AI in a single command. Your agent runs locally while your SageMaker endpoint handles inference.

## Before you begin

- [Install hf-aws](./overview#install) and configure your AWS credentials.
- [Deploy a model](./deploy) that supports tool calling and streaming OpenAI Chat Completions. Use an `InService` endpoint with one production variant and one container.

<details>
<summary class="cursor-pointer font-semibold">Required IAM permissions</summary>

Your AWS identity needs these permissions to connect to the endpoint:

- `sagemaker:DescribeEndpoint`, `sagemaker:DescribeEndpointConfig`, and `sagemaker:DescribeModel` to read the deployment settings.
- `sagemaker:CallWithBearerToken` on `*` to authenticate.
- `sagemaker:InvokeEndpoint` on the endpoint ARN to send requests.

</details>

To find your endpoint name, run `hf aws deployments list --region us-east-1` with your AWS Region.

## Launch your agent

<hfoptions id="harness">
<hfoption id="Pi">

Install [Pi 1.x](https://docs.pi.dev/latest/quickstart). From your project directory, launch Pi with your endpoint name and AWS Region.

```bash
hf aws pi ENDPOINT_NAME --region us-east-1
```

</hfoption>
<hfoption id="OpenCode">

Install [OpenCode 2.x](https://opencode.ai/download). From your project directory, launch OpenCode with your endpoint name and AWS Region.

```bash
hf aws opencode ENDPOINT_NAME --region us-east-1
```

</hfoption>
</hfoptions>

The CLI uses your AWS credentials to authenticate and reads the model ID and context window from the endpoint.

## Test your agent

Open a project that contains a README and ask your agent to read it:

```text
Read the README and summarize the purpose of this repository.
```

Check that the agent calls a file-reading tool and uses the README in its response.

## Troubleshooting

| Issue | What to check |
|---|---|
| Agent command not found | Check that your agent’s executable is on your `PATH`. |
| Endpoint unavailable | Verify the name and Region, then [check the endpoint status](./deploy#manage-an-endpoint). |
| 401 or 403 | Check the IAM permissions above. Refresh expired AWS credentials and relaunch the agent. |
| Agent replies without reading files | Verify that the model supports tool calling and the serving container has it enabled. |
| Streaming fails | Check that the endpoint supports streaming OpenAI Chat Completions. |

## Next steps

- [Use the CLI skill](./skills)
- [Deploy and manage models](./deploy)
