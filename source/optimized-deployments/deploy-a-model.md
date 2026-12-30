# Deploy a model

Deploy **Qwen3.8-27B** on Amazon SageMaker AI, send a test request, and delete the endpoint. Choose your configuration below to update the deployment instructions.

## Before you begin

- **AWS account and quota** Sign in to AWS and check your [SageMaker endpoint quota](https://console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) for the instance type and Region you plan to use.
- **IAM permissions** You need permission to create and manage SageMaker models, endpoint configurations, and endpoints. For the CLI, you also need permission to pass an existing [SageMaker execution role](../tutorials/sagemaker-sdk/setup-sagemaker-sdk#execution-role). For the AWS console, you need permission to manage CloudFormation stacks and create a role if you don't provide one.
- **Gated models only** Request access on the model's Hub page and accept its terms. Once approved, create a [fine-grained token](https://huggingface.co/settings/tokens) with read access to that model.

> [!WARNING]
> Anyone with `sagemaker:DescribeModel` access to the deployed model can read the token in its environment, even when CloudFormation masks the stack parameter.

## Choose a configuration

Start with **General purpose** for mixed traffic. Choose **Low latency** for interactive chat, **Maximum throughput** for many simultaneous requests, or **Long context** for long prompts.

Select an instance to compare its hourly price and [benchmark results](./benchmark-methodology).

<!-- GENERATED SELECTOR -->

<div data-configuration-root {@attach (root) => { const controls = root.querySelector("[data-configuration-controls]"); const scenario = controls.querySelector("select"); const description = controls.querySelector("[data-scenario-description]"); const choices = Array.from(controls.querySelectorAll("[data-instance-choice]")); const panels = Array.from(root.querySelectorAll("[data-configuration-panel]")); const apply = (choice) => { scenario.value = choice.dataset.scenario; description.textContent = scenario.selectedOptions[0].dataset.description; for (const input of choices) { input.closest("[data-row]").hidden = input.dataset.scenario !== scenario.value; input.checked = input === choice; } for (const panel of panels) panel.hidden = panel.dataset.configurationPanel !== choice.dataset.instanceChoice; const url = new URL(window.location.href); url.searchParams.set("instance", choice.dataset.instance); url.searchParams.set("scenario", choice.dataset.instanceChoice); history.replaceState(history.state, "", url.toString()); }; const restore = () => { const params = new URLSearchParams(window.location.search); const type = params.get("instance"); const requested = choices.find(choice => choice.dataset.instanceChoice === params.get("scenario") && (!type || choice.dataset.instance === type)); apply(requested || choices.find(choice => choice.dataset.instance === type) || choices[0]); }; const changeChoice = (event) => { if (event.target === scenario) { const available = choices.filter(input => input.dataset.scenario === scenario.value); const selected = choices.find(input => input.checked); apply(available.find(input => input.dataset.instance === selected.dataset.instance) || available[0]); } else if (choices.includes(event.target)) apply(event.target); }; const copyTemplate = async (event) => { const button = event.target.closest("[data-template-url]"); if (!button) return; const label = button.querySelector("span"); try { await navigator.clipboard.writeText(button.dataset.templateUrl); label.textContent = "Copied!"; setTimeout(() => { label.textContent = "Copy template URL"; }, 2000); } catch { window.prompt("Copy the template URL", button.dataset.templateUrl); } }; root.addEventListener("click", copyTemplate); controls.addEventListener("change", changeChoice); window.addEventListener("popstate", restore); restore(); controls.hidden = false; return () => { root.removeEventListener("click", copyTemplate); controls.removeEventListener("change", changeChoice); window.removeEventListener("popstate", restore); }; }}>

<div data-configuration-controls hidden>
<div class="not-prose my-4 overflow-hidden rounded-xl border border-gray-200 text-sm dark:border-gray-800">

<div class="flex flex-wrap items-center justify-between gap-3 p-4"><label class="font-semibold">Use case <select class="rounded-md border border-gray-300 bg-white px-3 py-2 dark:border-gray-700 dark:bg-gray-900"><option value="general" data-description="Balance response time and throughput.">General purpose</option><option value="long_context" data-description="Process long prompts and documents.">Long context</option><option value="low_latency" data-description="Get fast replies for interactive chat.">Low latency</option><option value="max_throughput" data-description="Maximize total output tokens per second.">Maximum throughput</option></select></label><span data-scenario-description class="text-gray-600 dark:text-gray-400"></span></div><div class="overflow-x-auto"><div style="min-width:560px;font-variant-numeric:tabular-nums"><div style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="border-y border-gray-200 bg-gray-50 px-3 py-2 text-xs text-gray-600 dark:border-gray-800 dark:bg-gray-800 dark:text-gray-400"><span class="text-left">Instance</span><span>First token</span><span>Total output</span><span>Concurrency</span><span>Price/h</span></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g7e-8xlarge-vllm-tp1-46fcab0c02--general" data-instance="ml.g7e.8xlarge" data-scenario="general"><span><strong>NVIDIA RTX PRO 6000</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g7e.8xlarge</span></span></span><span>0.797 s</span><span>153.2 tokens/s</span><span>8<span class="sr-only"> concurrent requests</span></span><strong>$6.59</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g6e-12xlarge-vllm-tp4-3c1075d1ab--general" data-instance="ml.g6e.12xlarge" data-scenario="general"><span><strong>4 × NVIDIA L40S</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g6e.12xlarge</span></span></span><span>1.943 s</span><span>87.8 tokens/s</span><span>4<span class="sr-only"> concurrent requests</span></span><strong>$13.12</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g5-12xlarge-vllm-tp4-f3bde5ab1d--general" data-instance="ml.g5.12xlarge" data-scenario="general"><span><strong>4 × NVIDIA A10G</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g5.12xlarge</span></span></span><span>1.927 s</span><span>85.4 tokens/s</span><span>8<span class="sr-only"> concurrent requests</span></span><strong>$7.09</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g7e-8xlarge-vllm-tp1-46fcab0c02--long_context" data-instance="ml.g7e.8xlarge" data-scenario="long_context"><span><strong>NVIDIA RTX PRO 6000</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g7e.8xlarge</span></span></span><span>4.839 s</span><span>27 tokens/s</span><span>2<span class="sr-only"> concurrent requests</span></span><strong>$6.59</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g5-12xlarge-vllm-tp4-f3bde5ab1d--low_latency" data-instance="ml.g5.12xlarge" data-scenario="low_latency"><span><strong>4 × NVIDIA A10G</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g5.12xlarge</span></span></span><span>0.597 s</span><span>75.4 tokens/s</span><span>4<span class="sr-only"> concurrent requests</span></span><strong>$7.09</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g6e-12xlarge-vllm-tp4-3c1075d1ab--low_latency" data-instance="ml.g6e.12xlarge" data-scenario="low_latency"><span><strong>4 × NVIDIA L40S</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g6e.12xlarge</span></span></span><span>0.787 s</span><span>62 tokens/s</span><span>2<span class="sr-only"> concurrent requests</span></span><strong>$13.12</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g7e-8xlarge-vllm-tp1-46fcab0c02--low_latency" data-instance="ml.g7e.8xlarge" data-scenario="low_latency"><span><strong>NVIDIA RTX PRO 6000</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g7e.8xlarge</span></span></span><span>0.489 s</span><span>47.2 tokens/s</span><span>2<span class="sr-only"> concurrent requests</span></span><strong>$6.59</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g7e-8xlarge-vllm-tp1-46fcab0c02--max_throughput" data-instance="ml.g7e.8xlarge" data-scenario="max_throughput"><span><strong>NVIDIA RTX PRO 6000</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g7e.8xlarge</span></span></span><span>0.523 s</span><span>607.9 tokens/s</span><span>32<span class="sr-only"> concurrent requests</span></span><strong>$6.59</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g6e-12xlarge-vllm-tp4-3c1075d1ab--max_throughput" data-instance="ml.g6e.12xlarge" data-scenario="max_throughput"><span><strong>4 × NVIDIA L40S</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g6e.12xlarge</span></span></span><span>0.836 s</span><span>539.1 tokens/s</span><span>32<span class="sr-only"> concurrent requests</span></span><strong>$13.12</strong></label></div><div data-row><label style="display:grid;grid-template-columns:2fr 1fr 1.15fr 1fr .75fr;align-items:center;gap:8px;text-align:right" class="cursor-pointer border-b border-gray-200 px-3 py-3 dark:border-gray-800 hover:bg-gray-50 dark:hover:bg-gray-800 has-[:checked]:bg-blue-50 dark:has-[:checked]:bg-gray-800"><span class="flex items-center gap-2 text-left"><input type="radio" name="deployment-instance" data-instance-choice="g5-12xlarge-vllm-tp4-f3bde5ab1d--max_throughput" data-instance="ml.g5.12xlarge" data-scenario="max_throughput"><span><strong>4 × NVIDIA A10G</strong><span class="block text-xs text-gray-600 dark:text-gray-400">ml.g5.12xlarge</span></span></span><span>0.676 s</span><span>272 tokens/s</span><span>16<span class="sr-only"> concurrent requests</span></span><strong>$7.09</strong></label></div></div></div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--general">

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">2–64</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">256–6,144</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">32–768</dd></div>
</dl>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--general" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">2–64</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">256–6,144</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">32–768</dd></div>
</dl>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--general" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">2–64</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">256–6,144</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">32–768</dd></div>
</dl>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--long_context" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">1–8</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">16,384–32,000</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">64–512</dd></div>
</dl>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--low_latency" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">1–32</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–1,536</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">16–384</dd></div>
</dl>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--low_latency" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">1–32</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–1,536</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">16–384</dd></div>
</dl>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--low_latency" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">1–32</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–1,536</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">16–384</dd></div>
</dl>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--max_throughput" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">16–256</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–2,048</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">256–2,048</dd></div>
</dl>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--max_throughput" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">16–256</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–2,048</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">256–2,048</dd></div>
</dl>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--max_throughput" hidden>

<dl class="grid grid-cols-2 gap-3 bg-gray-50 p-4 sm:grid-cols-4 dark:bg-gray-800">
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Max context</dt><dd class="font-semibold">32,768 tokens</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Tested concurrency</dt><dd class="font-semibold">16–256</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Input tokens</dt><dd class="font-semibold">64–2,048</dd></div>
<div><dt class="text-sm text-gray-600 dark:text-gray-400">Output tokens</dt><dd class="font-semibold">256–2,048</dd></div>
</dl>

</div>

</div>
</div>


<!-- END SELECTOR -->

## Deploy your model

> [!NOTE]
> Deployment time depends on the model and instance type. You incur charges while the endpoint is running, even without traffic. [Delete the endpoint](#clean-up) when you're done.

<!-- GENERATED DEPLOY -->

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--general">

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 \
    --name qwen3-8-27b-g7e-8xlarge-general-1021f6ff44 --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg7e-8xlarge-vllm-tp1-46fcab0c02.json&amp;stackName=qwen3-8-27b-g7e-8xlarge-general-1021f6ff44&amp;param_EndpointName=qwen3-8-27b-g7e-8xlarge-general-1021f6ff44">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g7e-8xlarge-vllm-tp1-46fcab0c02.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g7e.8xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--general" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab \
    --name qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg6e-12xlarge-vllm-tp4-3c1075d1ab.json&amp;stackName=qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d&amp;param_EndpointName=qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g6e-12xlarge-vllm-tp4-3c1075d1ab.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g6e.12xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--general" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d \
    --name qwen3-8-27b-g5-12xlarge-general-dd300a82fe --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg5-12xlarge-vllm-tp4-f3bde5ab1d.json&amp;stackName=qwen3-8-27b-g5-12xlarge-general-dd300a82fe&amp;param_EndpointName=qwen3-8-27b-g5-12xlarge-general-dd300a82fe">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g5-12xlarge-vllm-tp4-f3bde5ab1d.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g5.12xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--long_context" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 \
    --name qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8 --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg7e-8xlarge-vllm-tp1-46fcab0c02.json&amp;stackName=qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8&amp;param_EndpointName=qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g7e-8xlarge-vllm-tp1-46fcab0c02.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g7e.8xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--low_latency" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d \
    --name qwen3-8-27b-g5-12xlarge-low-latency-116e30909e --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg5-12xlarge-vllm-tp4-f3bde5ab1d.json&amp;stackName=qwen3-8-27b-g5-12xlarge-low-latency-116e30909e&amp;param_EndpointName=qwen3-8-27b-g5-12xlarge-low-latency-116e30909e">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g5-12xlarge-vllm-tp4-f3bde5ab1d.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g5.12xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--low_latency" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab \
    --name qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg6e-12xlarge-vllm-tp4-3c1075d1ab.json&amp;stackName=qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d&amp;param_EndpointName=qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g6e-12xlarge-vllm-tp4-3c1075d1ab.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g6e.12xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--low_latency" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 \
    --name qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4 --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg7e-8xlarge-vllm-tp1-46fcab0c02.json&amp;stackName=qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4&amp;param_EndpointName=qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g7e-8xlarge-vllm-tp1-46fcab0c02.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g7e.8xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--max_throughput" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g7e-8xlarge-vllm-tp1-46fcab0c02 \
    --name qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26 --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg7e-8xlarge-vllm-tp1-46fcab0c02.json&amp;stackName=qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26&amp;param_EndpointName=qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g7e-8xlarge-vllm-tp1-46fcab0c02.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g7e.8xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--max_throughput" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g6e-12xlarge-vllm-tp4-3c1075d1ab \
    --name qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079 --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg6e-12xlarge-vllm-tp4-3c1075d1ab.json&amp;stackName=qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079&amp;param_EndpointName=qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g6e-12xlarge-vllm-tp4-3c1075d1ab.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g6e.12xlarge` endpoint instance in `us-east-1`.


</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--max_throughput" hidden>

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Install [hf-aws](./../cli/overview) and configure your AWS credentials. Preview the configuration with `--inspect`, then deploy it using your SageMaker execution role.

```bash
hf extensions install huggingface/hf-aws
hf aws deploy Qwen/Qwen3.8-27B --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d --region us-east-1 --inspect
```

Replace `YOUR_SAGEMAKER_EXECUTION_ROLE` with your role name. The command waits for `InService`.

```bash
hf aws deploy Qwen/Qwen3.8-27B \
    --recipe g5-12xlarge-vllm-tp4-f3bde5ab1d \
    --name qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b --region us-east-1 \
    --role-name YOUR_SAGEMAKER_EXECUTION_ROLE
```

</hfoption>
<hfoption id="AWS console">

<div class="not-prose my-3 flex flex-wrap items-center gap-4 text-sm"><a class="inline-flex items-center rounded-lg border border-gray-300 px-3 py-2 font-semibold text-gray-900 hover:bg-gray-50 dark:border-gray-700 dark:text-gray-100 dark:hover:bg-gray-800" target="_blank" rel="noopener" href="https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacks/quickcreate?templateURL=https%3A%2F%2Fhf-sagemaker-recipes.s3.us-east-1.amazonaws.com%2Ftemplates%2Fqwen-qwen3-8-27b%2Fg5-12xlarge-vllm-tp4-f3bde5ab1d.json&amp;stackName=qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b&amp;param_EndpointName=qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b">Open in CloudFormation ↗</a><button type="button" data-template-url="https://hf-sagemaker-recipes.s3.us-east-1.amazonaws.com/templates/qwen-qwen3-8-27b/g5-12xlarge-vllm-tp4-f3bde5ab1d.json" class="inline-flex cursor-pointer items-center gap-1.5 py-2 text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="7" y="7" width="10" height="11" rx="2"/><path d="M5 13H4Q2 13 2 11V4Q2 2 4 2H11Q13 2 13 4V5"/></svg><span aria-live="polite">Copy template URL</span></button></div>

1. Keep the prefilled stack and endpoint names.
2. Enter an existing role ARN in **ExecutionRoleArn** or leave it blank to create a role. Leave **HuggingFaceToken** blank.
3. Acknowledge IAM resource creation, select **Create stack**, and wait for `CREATE_COMPLETE`.

</hfoption>
</hfoptions>

Before deploying, make sure your [SageMaker quota](https://us-east-1.console.aws.amazon.com/servicequotas/home/services/sagemaker/quotas) allows at least one `ml.g5.12xlarge` endpoint instance in `us-east-1`.


</div>


<!-- END DEPLOY -->

## Invoke the endpoint

Choose a client to test the endpoint. Keep the same use case and instance selected through cleanup.

<!-- GENERATED INVOKE -->

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--general">

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g7e-8xlarge-general-1021f6ff44 --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g7e-8xlarge-general-1021f6ff44", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g7e-8xlarge-general-1021f6ff44"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--general" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--general" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g5-12xlarge-general-dd300a82fe --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g5-12xlarge-general-dd300a82fe", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g5-12xlarge-general-dd300a82fe"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--long_context" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8 --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--low_latency" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g5-12xlarge-low-latency-116e30909e --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g5-12xlarge-low-latency-116e30909e", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g5-12xlarge-low-latency-116e30909e"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--low_latency" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--low_latency" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4 --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--max_throughput" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26 --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--max_throughput" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079 --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--max_throughput" hidden>

<hfoptions id="client">
<hfoption id="HF CLI">

```bash
hf aws deployments invoke qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b --region us-east-1 --input "What is the capital of France?"
```

</hfoption>
<hfoption id="SageMaker SDK">

```bash
pip install -U sagemaker-core
```

```python
import json
from sagemaker.core.resources import Endpoint

endpoint = Endpoint.get(endpoint_name="qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b", region="us-east-1")
response = endpoint.invoke(
    content_type="application/json",
    body=json.dumps({
        "model": "Qwen/Qwen3.8-27B",
        "messages": [{"role": "user", "content": "What is the capital of France?"}],
    }),
)
print(json.loads(response.body.read())["choices"][0]["message"]["content"])
```

</hfoption>
<hfoption id="OpenAI SDK">

The [OpenAI-compatible endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints-openai-compatible.html) uses a temporary token generated from your AWS credentials. You need `sagemaker:CallWithBearerToken` and `sagemaker:InvokeEndpoint` permissions.

```bash
pip install -U openai sagemaker-core
```

```python
from openai import OpenAI
from sagemaker.core.token_generator import generate_token

region = "us-east-1"
endpoint_name = "qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b"
client = OpenAI(
    base_url=f"https://runtime.sagemaker.{region}.amazonaws.com/endpoints/{endpoint_name}/openai/v1",
    api_key=generate_token(region=region),  # valid for up to 12 hours
)

response = client.chat.completions.create(
    model="Qwen/Qwen3.8-27B",
    messages=[{"role": "user", "content": "Explain what a hash table is in two sentences."}],
    stream=True,
)
for chunk in response:
    if not chunk.choices:
        continue
    delta = chunk.choices[0].delta
    print(getattr(delta, "reasoning", None) or "", end="")
    print(delta.content or "", end="")
```

</hfoption>
</hfoptions>

</div>


<!-- END INVOKE -->

## Clean up

<!-- GENERATED CLEANUP -->

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--general">

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g7e-8xlarge-general-1021f6ff44 --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g7e-8xlarge-general-1021f6ff44` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--general" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g6e-12xlarge-general-bb63d08f0d` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--general" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g5-12xlarge-general-dd300a82fe --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g5-12xlarge-general-dd300a82fe` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--long_context" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8 --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g7e-8xlarge-long-context-cd8021c7a8` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--low_latency" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g5-12xlarge-low-latency-116e30909e --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g5-12xlarge-low-latency-116e30909e` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--low_latency" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g6e-12xlarge-low-latency-2fe9bc956d` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--low_latency" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4 --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g7e-8xlarge-low-latency-82df8f25d4` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g7e-8xlarge-vllm-tp1-46fcab0c02--max_throughput" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26 --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g7e-8xlarge-max-throughput-af20ffac26` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g6e-12xlarge-vllm-tp4-3c1075d1ab--max_throughput" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079 --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g6e-12xlarge-max-throughput-3a06e67079` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

<div data-configuration-panel="g5-12xlarge-vllm-tp4-f3bde5ab1d--max_throughput" hidden>

Endpoints incur charges while running, even without traffic. Delete the endpoint when you're done.

<hfoptions id="deploy">
<hfoption id="Hugging Face CLI">

Delete the CLI deployment with:

```bash
hf aws deployments delete qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b --yes --wait --region us-east-1
```

</hfoption>
<hfoption id="AWS console">

Delete the `qwen3-8-27b-g5-12xlarge-max-throughput-e5c01a130b` stack in the [CloudFormation console](https://us-east-1.console.aws.amazon.com/cloudformation/home) to remove its resources.

</hfoption>
</hfoptions>

</div>

</div>

<!-- END CLEANUP -->

## Troubleshooting

| Issue | What to check |
|---|---|
| Insufficient quota | Request a quota increase for the instance type in your Region. |
| Insufficient capacity | Choose another available instance or retry later. |
| Deployment failed | Check [endpoint status and logs](../cli/deploy#manage-an-endpoint) or the stack's **Events** tab. |
| AWS multi-session sign-in loop | Copy the template URL from the **AWS console** tab above. In CloudFormation, choose **Create stack** → **With new resources (standard)** → **Amazon S3 URL** and paste it. |
| Gated model access denied | Check that the token belongs to an approved account and grants read access to the model. |

## Next steps

- [Model catalog](./model-catalog)
- [Benchmark methodology](./benchmark-methodology)
- [Connect your coding agent](../cli/agents)
- [Deploy and manage models](../cli/deploy)
