# Hugging Face on AWS

<img class="w-full" src="https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/sagemaker/new-cover.png" alt="Hugging Face on AWS"/>

Hugging Face partners with Amazon Web Services (AWS) to democratize artificial intelligence, enabling developers to build, train, and deploy state-of-the-art machine learning models on AWS cloud infrastructure.

AWS customers can train and deploy models from the [**Hugging Face Hub**](https://huggingface.co/models) or the [**Hugging Face CLI**](./quickstart/deploy-from-cli) on Amazon SageMaker AI or any other compute service. Hugging Face [**Deep Learning Containers (DLCs)**](./reference/dlcs) and AWS Deep Learning Amazon Machine Images (DLAMIs) make it easier to run these workloads across a range of AWS hardware, including GPUs and [**AWS Trainium**](./neuron/trainium).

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
  <a class="group flex flex-col rounded-xl border border-pink-100 bg-linear-to-br from-pink-50 px-6 py-5 no-underline! dark:border-gray-850 dark:from-pink-500/10" href="./cli/overview">
    <div class="mb-2 text-lg font-semibold text-pink-600 dark:text-pink-300">CLI</div>
    <p class="mb-4 grow text-sm text-gray-600 dark:text-gray-400">Deploy models and manage SageMaker endpoints from your terminal with the Hugging Face CLI.</p>
    <span class="text-sm font-semibold text-gray-800 group-hover:text-pink-600 dark:text-gray-200 group-hover:underline">Explore CLI →</span>
  </a>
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
