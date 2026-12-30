# Use the CLI skill

The [Agent Skill bundled with hf-aws](https://github.com/huggingface/hf-aws/blob/main/skills/hf-aws/SKILL.md) teaches your coding agent to use the Hugging Face CLI to compare deployment options, deploy Hub models, and troubleshoot Amazon SageMaker AI endpoints.

## Install the skill

[Install hf-aws and configure your AWS credentials](./overview#install). From your project directory, run:

```bash
hf aws skills install
```

This creates `.agents/skills/hf-aws/SKILL.md`. Start your coding agent in the same project so it can discover the skill.

To share the skill across projects, use `hf aws skills install --global`. This installs it in `~/.agents/skills/hf-aws/` for agents that read skills from your home directory.

## Ask your agent

Start by comparing configurations for the model in the [deployment guide](./deploy).

```text
Use hf-aws to compare DeepSeek-V4.1-Flash-1017 recipes by cost per
million output tokens. Check my SageMaker quota in us-east-1 for the
lowest-cost measured option and show me a dry run before deploying.
```

Once you've reviewed the instance type and hourly price, you can ask your agent to deploy and test the model.

```text
Deploy the recipe we reviewed as deepseek-demo in us-east-1.
Wait for the endpoint to be ready, then send a test request.
```

If deployment fails, ask your agent to investigate.

```text
Check the status and recent logs for deepseek-demo in us-east-1.
Explain the failure and suggest a fix.
```

## Clean up

SageMaker charges for running instances even when idle. When you're done, ask your agent to delete the endpoint.

```text
Delete deepseek-demo in us-east-1 and wait for deletion to finish.
```

## Next steps

- [Deploy and manage models from the terminal](./deploy)
- [Connect your coding agent to a SageMaker endpoint](./agents)
