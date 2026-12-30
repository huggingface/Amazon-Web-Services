# Hugging Face CLI

[`hf-aws`](https://github.com/huggingface/hf-aws) extends the Hugging Face CLI with commands to deploy Hub models on Amazon SageMaker AI. From your terminal, you can compare configurations, check quotas, manage endpoints, and connect coding agents to models running in your AWS account.

![Deploy a Hub model on Amazon SageMaker AI with hf aws sagemaker deploy](https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/hf-aws/thumbnail.png)

You can also ask your coding agent to compare deployment options, create endpoints, and troubleshoot failures with the bundled Agent Skill. See [Use the CLI skill](./skills).

## Install

Install the [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) with Python 3.10 or later, then add the extension.

```bash
hf extensions install huggingface/hf-aws
hf aws --help
```

## Authenticate

The extension uses your [AWS credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html). Use `--profile` to select a named profile and `--region` to override its Region.

For gated or private models, run `hf auth login` with a Hugging Face account that has access to the model.

## Commands

| Command | What it does |
|---|---|
| `hf aws models` | Browse models and inspect a model's details |
| `hf aws instances` | Compare instance hardware and prices |
| `hf aws estimate` | Estimate model memory requirements |
| `hf aws quota` | Check regional SageMaker quotas |
| `hf aws recipes list` | Compare optimized deployment configurations |
| `hf aws deploy` | Preview or create an endpoint |
| `hf aws deployments` | List, inspect, invoke, scale, and delete endpoints |
| `hf aws pi`, `hf aws opencode` | Launch a coding agent on an existing endpoint |
| `hf aws skills install` | Install the bundled hf-aws skill |

## Next steps

- [Deploy your first model with the HF CLI](../quickstart/deploy-from-cli)
- [Deploy and manage models](./deploy)
- [Connect your coding agent](./agents)
- [Use the CLI skill](./skills)
