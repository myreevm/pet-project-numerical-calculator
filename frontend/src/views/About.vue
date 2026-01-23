<template>
  <div class="container mx-auto px-4 py-10 max-w-5xl">
    <!-- Header -->
    <div class="mb-10 text-center">
      <h1 class="text-3xl md:text-4xl font-bold mb-4">
        Numerical Methods Calculator
      </h1>
      <p class="text-gray-800 dark:text-gray-200 text-lg">
        Образовательный веб-сервис для численного решения математических задач
      </p>
    </div>

    <!-- About project -->
    <section class="mb-10">
      <h2 class="section-title">О проекте</h2>
      <p class="text-gray-800 dark:text-gray-200">
        Данный проект предназначен для численного решения задач математического анализа,
        обыкновенных дифференциальных уравнений и уравнений математической физики.
        Основной акцент сделан на наглядность, корректность численных схем и удобство
        использования.
      </p>
    </section>

    <!-- Audience -->
    <section class="mb-10">
      <h2 class="section-title">Для кого этот сайт</h2>
      <ul class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <li class="card bg-gray-200 dark:bg-gray-800">🎓 Студенты технических и физико-математических направлений</li>
        <li class="card bg-gray-200 dark:bg-gray-800">👨‍🏫 Преподаватели и научные руководители</li>
        <li class="card bg-gray-200 dark:bg-gray-800">🧑‍💻 Исследователи и инженеры</li>
      </ul>
    </section>

    <!-- Features -->
    <section class="mb-10">
      <h2 class="section-title">Реализованные возможности</h2>
      <ul class="list-disc list-inside text-gray-800 dark:text-gray-200 space-y-2">
        <li>Численное дифференцирование и интегрирование</li>
        <li>Решение ОДУ первого и второго порядка</li>
        <li>Параболические, эллиптические и гиперболические уравнения</li>
        <li>Задачи с дробными производными</li>
        <li>Обратные задачи математической физики</li>
        <li>Прикладные математические модели</li>
      </ul>
    </section>

    <!-- Technologies -->
    <section class="mb-10">
      <h2 class="section-title">Используемые технологии</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="card bg-gray-200 dark:bg-gray-800">
          <h3 class="font-semibold mb-2">Frontend</h3>
          <p>Vue 3, Vite, Tailwind CSS</p>
        </div>
        <div class="card bg-gray-200 dark:bg-gray-800">
          <h3 class="font-semibold mb-2">Численные методы</h3>
          <p>Разностные схемы, итерационные методы, методы аппроксимации</p>
        </div>
      </div>
    </section>

    <!-- Goal -->
    <section class="mb-10">
      <h2 class="section-title">Цель проекта</h2>
      <p class="text-gray-800 dark:text-gray-200">
        Проект разработан в учебных и исследовательских целях и может использоваться
        как инструмент для изучения численных методов и проверки вычислительных экспериментов.
      </p>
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
  @apply rounded-2xl p-5 shadow-md;
}
</style>
