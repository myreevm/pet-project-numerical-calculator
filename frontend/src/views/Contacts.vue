<template>
  <div class="container mx-auto px-4 py-10 max-w-5xl">
    <!-- Header -->
    <div class="mb-10 text-center">
      <h1 class="text-3xl md:text-4xl font-bold mb-4">Контакты</h1>
      <p class="text-gray-400 text-lg">
        Связь с автором проекта и полезные ссылки
      </p>
    </div>

    <!-- Contact cards -->
    <section class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12">
      <!-- Author -->
      <div class="card">
        <h2 class="section-title">Автор проекта</h2>
        <p class="section-text mb-4">
          Numerical Methods Calculator — учебно-исследовательский проект,
          разработанный в рамках изучения численных методов и математического моделирования.
        </p>
        <ul class="space-y-2 text-gray-300">
          <li><span class="font-semibold">Имя:</span> Марк Мыреев</li>
          <li><span class="font-semibold">Статус:</span> студент / исследователь</li>
        </ul>
      </div>

      <!-- Contacts -->
      <div class="card">
        <h2 class="section-title">Контактная информация</h2>
        <ul class="space-y-3 text-gray-300">
          <li>📧 Email: <span class="text-indigo-400">myreevmark06@gmail.com</span></li>
          <li>💻 GitHub: <span class="text-indigo-400">github.com/myreevm</span></li>
          <li>✈️ Telegram: <span class="text-indigo-400">@myreev1</span></li>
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
  @apply text-gray-300 leading-relaxed;
}

.card {
  @apply bg-gray-800/70 rounded-2xl p-6 shadow-md;
}
</style>
