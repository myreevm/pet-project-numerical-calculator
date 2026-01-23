<template>
  <div class="container mx-auto px-4 py-10 max-w-5xl">
    <!-- Header -->
    <div class="mb-10 text-center">
      <h1 class="text-3xl md:text-4xl font-bold mb-4">{{ $t('contacts.contacts') }}</h1>
      <p class="text-gray-700 dark:text-gray-200 text-lg">
        {{ $t("contacts.description1") }}
      </p>
    </div>

    <!-- Contact cards -->
    <section class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
      <!-- Author -->
      <div class="card bg-gray-200 dark:bg-gray-800">
        <h2 class="section-title">{{ $t("contacts.authorOfTheProject") }}</h2>
        <p class="section-text mb-4">
          {{ $t("contacts.description2") }}
        </p>
        <ul class="space-y-2 text-gray-300">
          <li class="text-gray-700 dark:text-gray-200"><span class="font-semibold">{{ $t("contacts.name") }}</span> {{ $t("contacts.markmyreev") }}</li>
          <li class="text-gray-700 dark:text-gray-200"><span class="font-semibold">{{ $t("contacts.status") }}</span> {{ $t("contacts.student") }}</li>
        </ul>
      </div>

      <!-- Contacts -->
      <div class="card bg-gray-200 dark:bg-gray-800">
        <h2 class="section-title">{{ }}</h2>
        <ul class="space-y-3 text-gray-300">
          <li class="text-gray-700 dark:text-gray-200">📧 Email: <span class="text-indigo-700 dark:text-indigo-300">myreevmark06@gmail.com</span></li>
          <li class="text-gray-700 dark:text-gray-200">💻 GitHub: <span class="text-indigo-700 dark:text-indigo-300">github.com/myreevm</span></li>
          <li class="text-gray-700 dark:text-gray-200">✈️ Telegram: <span class="text-indigo-700 dark:text-indigo-300">@myreev1</span></li>
        </ul>
      </div>
    </section>

    <!-- Feedback -->
    <section class="mb-12">
      <h2 class="section-title text-center mb-6">Обратная связь</h2>
      <div class="card max-w-2xl mx-auto">
        <p class="section-text">
          Если у вас есть предложения по улучшению проекта, замечания по реализации
          численных методов или идеи для новых разделов — буду рад обратной связи.
        </p>
      </div>
    </section>

  </div>
</template>

<script setup>

</script>

<style scoped>
.section-title {
  @apply text-2xl font-semibold mb-4;
}

.section-text {
  @apply leading-relaxed;
}

.card {
  @apply rounded-2xl p-6 shadow-md;
}
</style>
