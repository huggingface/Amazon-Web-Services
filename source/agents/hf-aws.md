# hf-aws

`hf-aws` adds the `hf aws` command to the Hugging Face CLI. Use it to deploy Hub models on Amazon SageMaker AI, manage endpoints, and connect a local coding agent to a model running in your AWS account.

## Install hf-aws

Install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) with Python 3.10 or later, then add the extension.

```bash
hf extensions install huggingface/hf-aws
hf aws --help
```

The extension uses your configured AWS credentials. To use a named AWS profile, pass `--profile PROFILE_NAME` to the command.

## Choose a deployment

An optimized deployment, or recipe, pairs a model with an instance type, a container, and inference settings. Compare recipes for a model by cost per million output tokens.

```bash
hf aws recipes list --model-id Qwen/Qwen3-4B-Instruct-2507 --order-by cost
```

By default, `hf aws deploy` selects a recipe for you. To preview a specific configuration without creating an endpoint, replace `RECIPE_ID` with an ID from the list.

```bash
hf aws deploy Qwen/Qwen3-4B-Instruct-2507 --recipe RECIPE_ID --region us-east-1 --inspect
```

Follow the [CLI quickstart](../quickstart/deploy-from-cli) to deploy the model, send a request, and delete the endpoint when you're done.

## Check an endpoint

List your endpoints, then replace `ENDPOINT_NAME` with a name from the list to check its status and recent logs. Use the AWS Region where you deployed the model.

```bash
hf aws deployments list --region us-east-1
hf aws deployments status ENDPOINT_NAME --region us-east-1
hf aws deployments logs ENDPOINT_NAME --region us-east-1 --tail 20
```

## Connect a coding agent

Choose an `InService` endpoint that supports streaming chat completions and tool calling. From your project directory, run the command for the agent you installed.

| Agent | Command |
|---|---|
| Pi | `hf aws pi ENDPOINT_NAME --region us-east-1` |
| OpenCode | `hf aws opencode ENDPOINT_NAME --region us-east-1` |

The agent runs locally and sends requests to your endpoint. See [Connect agent harnesses](./agent-harnesses) for the required permissions and configuration options.

## Install the hf-aws skill

The bundled skill gives your coding agent instructions for managing deployments with `hf aws`. Install it from your project directory.

```bash
hf aws skills install
```

This writes `.agents/skills/hf-aws/SKILL.md` in your project. Add `--global` to install it in your home directory instead. For more SageMaker workflows, see [Manage SageMaker with skills](./sagemaker-skills).
