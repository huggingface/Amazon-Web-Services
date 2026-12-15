# Hugging Face on AWS

<img class="w-full" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/new-cover.png" alt="Hugging Face on AWS"/>

Build AI applications on Amazon Web Services (AWS) with models, datasets, and open-source libraries from Hugging Face. You can deploy a model directly from the [Hugging Face Hub](https://huggingface.co/models) to Amazon SageMaker AI, fine-tune it on your own data, or train a model from scratch.

Hugging Face and AWS build and maintain [Deep Learning Containers (DLCs)](./reference/dlcs) for SageMaker AI. These images come with training libraries and inference engines preinstalled. The teams also collaborate on native support for [AWS Trainium](./neuron/trainium) in Transformers, Diffusers, and TRL.

## Where to start

<div class="grid grid-cols-1 gap-4 sm:grid-cols-2 my-6 not-prose" style="grid-auto-rows: 1fr;">
  <div class="flex flex-col rounded-xl border border-orange-100 bg-linear-to-br from-orange-50 px-6 py-5 dark:border-gray-850 dark:from-orange-500/10">
    <div class="mb-2 text-lg font-semibold text-orange-600 dark:text-orange-300">Quickstart</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Deploy your first model on Amazon SageMaker AI.</p>
    <div class="flex flex-wrap gap-x-6 gap-y-2 text-sm font-semibold">
      <a class="no-underline! text-gray-800 hover:text-orange-800 dark:text-gray-200 dark:hover:text-orange-200" href="./quickstart/deploy-from-hub">Deploy from the Hub →</a>
      <a class="no-underline! text-gray-800 hover:text-orange-800 dark:text-gray-200 dark:hover:text-orange-200" href="./quickstart/deploy-from-cli">Deploy with the HF CLI →</a>
    </div>
  </div>
  <div class="flex flex-col rounded-xl border border-pink-200 bg-linear-to-br from-pink-50 px-6 py-5 dark:border-gray-850 dark:from-pink-500/10">
    <div class="mb-2 text-lg font-semibold text-pink-600 dark:text-pink-300">Agents</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Connect a coding agent to your model or use it to manage SageMaker deployments.</p>
    <div class="flex flex-wrap gap-x-6 gap-y-2 text-sm font-semibold">
      <a class="no-underline! text-gray-800 hover:text-pink-600 dark:text-gray-200 dark:hover:text-pink-300" href="./agents/agent-harnesses">Connect an agent →</a>
      <a class="no-underline! text-gray-800 hover:text-pink-600 dark:text-gray-200 dark:hover:text-pink-300" href="./agents/sagemaker-skills">Manage SageMaker →</a>
    </div>
  </div>
  <a class="group flex flex-col rounded-xl border border-green-100 bg-linear-to-br from-green-50 px-6 py-5 no-underline! dark:border-gray-850 dark:from-green-500/10" href="./optimized-deployments/overview">
    <div class="mb-2 text-lg font-semibold text-green-600 dark:text-green-300">Optimized Deployments</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Compare cost and performance across hardware options for your model.</p>
    <span class="text-sm font-semibold text-gray-800 group-hover:text-green-500 dark:text-gray-200 group-hover:underline">Explore optimized deployments →</span>
  </a>
  <a class="group flex flex-col rounded-xl border border-blue-100 bg-linear-to-br from-blue-50 px-6 py-5 no-underline! dark:border-gray-850 dark:from-blue-500/10" href="./neuron/trainium">
    <div class="mb-2 text-lg font-semibold text-blue-600 dark:text-blue-300">Neuron</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Train and run models on AWS Trainium with Hugging Face libraries.</p>
    <span class="text-sm font-semibold text-gray-800 group-hover:text-blue-600 dark:text-gray-200 group-hover:underline">Explore Neuron →</span>
  </a>
  <a class="group flex flex-col rounded-xl border border-purple-100 bg-linear-to-br from-purple-50 px-6 py-5 no-underline! dark:border-gray-850 dark:from-purple-500/10" href="./tutorials/sagemaker-sdk/sagemaker-sdk-quickstart">
    <div class="mb-2 text-lg font-semibold text-purple-600 dark:text-purple-300">SageMaker SDK</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Train and deploy models on SageMaker from Python.</p>
    <span class="text-sm font-semibold text-gray-800 group-hover:text-purple-500 dark:text-gray-200 group-hover:underline">Explore the SDK →</span>
  </a>
  <a class="group flex flex-col rounded-xl border border-teal-100 bg-linear-to-br from-teal-50 px-6 py-5 no-underline! dark:border-gray-850 dark:from-teal-500/10" href="./examples">
    <div class="mb-2 text-lg font-semibold text-teal-600 dark:text-teal-300">Examples</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Try SageMaker notebooks to fine-tune a model, generate images, or extract text from documents.</p>
    <span class="text-sm font-semibold text-gray-800 group-hover:text-teal-600 dark:text-gray-200 group-hover:underline">Explore examples →</span>
  </a>
</div>
