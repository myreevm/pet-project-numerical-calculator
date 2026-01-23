<template>
  <div class="container mx-auto px-4 py-10 max-w-5xl">
    <!-- Header -->
    <div class="mb-10 text-center">
      <h1 class="text-3xl md:text-4xl font-bold mb-4">
        {{ $t('about.numericalMethodsCalculator') }}
      </h1>
      <p class="text-gray-800 dark:text-gray-200 text-lg">
        {{ $t('about.description1') }}
      </p>
    </div>

    <!-- About project -->
    <section class="mb-10">
      <h2 class="section-title">{{ $t('about.aboutProject') }}</h2>
      <p class="text-gray-800 dark:text-gray-200">
        {{ $t('about.description2') }}
      </p>
    </section>

    <!-- Audience -->
    <section class="mb-10">
      <h2 class="section-title">{{ $t('about.whoIsThisSiteFor') }}</h2>
      <ul class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <li class="card bg-gray-200 dark:bg-gray-800">{{ $t('about.forStudents') }}</li>
        <li class="card bg-gray-200 dark:bg-gray-800">{{ $t('about.forTeachers') }}</li>
        <li class="card bg-gray-200 dark:bg-gray-800">{{ $t('about.forResearchers') }}</li>
      </ul>
    </section>

    <!-- Features -->
    <section class="mb-10">
      <h2 class="section-title">{{ $t('about.capabilitiesRealized') }}</h2>
      <ul class="list-disc list-inside text-gray-800 dark:text-gray-200 space-y-2">
        <li>{{ $t('about.numericalDifferentiationAndIntegration') }}</li>
        <li>{{ $t('about.solutionOfFirstAndSecondOrderODE') }}</li>
        <li>{{ $t('about.parabolicEllipticAndHyperbolicEquations') }}</li>
        <li>{{ $t('about.problemsWithFractionalDerivatives') }}</li>
        <li>{{ $t('about.inverseProblemsOfMathematicalPhysics') }}</li>
        <li>{{ $t('about.appliedMathematicalModels') }}</li>
      </ul>
    </section>

    <!-- Technologies -->
    <section class="mb-10">
      <h2 class="section-title">{{ $t('about.technologiesUsed') }}</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="card bg-gray-200 dark:bg-gray-800">
          <h3 class="font-semibold mb-2">Frontend</h3>
          <p>Vue 3, Vite, Tailwind CSS</p>
        </div>
        <div class="card bg-gray-200 dark:bg-gray-800">
          <h3 class="font-semibold mb-2">Backend</h3>
          <p>FastAPI</p>
        </div>
      </div>
    </section>

    <!-- Goal -->
    <section class="mb-10">
      <h2 class="section-title">{{ $t('about.projectGoal') }}</h2>
      <p class="text-gray-800 dark:text-gray-200">
        {{ $t('about.goalDescription') }}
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
