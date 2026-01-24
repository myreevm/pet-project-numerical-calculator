<template>
    <div class="container mx-auto px-4 py-8 md:py-12 max-w-4xl">
      <!-- Header with Theme Toggle -->
      <div class="flex justify-between items-center mb-8">
        <div class="flex items-center gap-3">
          <svg class="w-8 h-8 text-blue-600 dark:text-blue-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
          </svg>
          <h1 class="text-2xl md:text-3xl font-bold text-gray-800 dark:text-white">
            {{ $t('stg.numericalModelingOfSolidTumorGrowth') }}
          </h1>
        </div>
      </div>

      <!-- Main Card -->
      <div class="
        rounded-3xl shadow-2xl p-6 md:p-8 transition-colors duration-300
        bg-white/80 dark:bg-gray-800/50 backdrop-blur-sm
      ">
        <!-- Form -->
        <div class="
          mb-6 p-4 rounded-2xl backdrop-blur-sm shadow-sm
          bg-white/70 text-gray-800
          dark:bg-gray-800/50 dark:text-gray-200
        ">
          <h2 class="text-xl font-semibold mb-3 text-blue-600 dark:text-blue-400">
            {{ $t('stg.statementOfTheProblem') }}
          </h2>
          <p>
            {{ $t('stg.aSystemOfDifferentialEquationsIsConsidered') }}
          </p>

          <p class="text-center my-4 font-mono text-lg italic" v-if="params.method === 'withdiffusion'">
            \(
            \begin{cases}
            \dfrac{\partial u_1}{\partial t} = D_1 \dfrac{\partial^2 u_1}{\partial x^2} + \mu_1 u_1 - \mu_1 u_1 u_3 - \gamma1 u_1 u_3, \\[6pt]
            \dfrac{\partial u_2}{\partial t} = D_2 \dfrac{\partial^2 u_2}{\partial x^2} + \mu_2 u_2 (1 - u_2) - \mu_2 u_2 u_3 - \gamma_2 u_1 u_2 - \gamma_3 u_2 u_3, \\[6pt]
            \dfrac{\partial u_3}{\partial t} = (\gamma2 u_1 u_2 + \gamma1 u_1 u_3 + \gamma3 u_2 u_3)(1 - u_3). \\[6pt]
            \end{cases}
            \)
          </p>
          <p class="text-center my-4 font-mono text-lg italic" v-else-if="params.method === 'withoutdiffusion'">
            \(
            \begin{cases}
            \dfrac{\partial u_1}{\partial t} = \mu_1 u_1 - \mu_1 u_1 u_3 - \gamma1 u_1 u_3, \\[6pt]
            \dfrac{\partial u_2}{\partial t} = \mu_2 u_2 (1 - u_2) - \mu_2 u_2 u_3 - \gamma_2 u_1 u_2 - \gamma_3 u_2 u_3, \\[6pt]
            \dfrac{\partial u_3}{\partial t} = (\gamma2 u_1 u_2 + \gamma1 u_1 u_3 + \gamma3 u_2 u_3)(1 - u_3). \\[6pt]
            \end{cases}
            \)
          </p>

          <p>
            \(t > 0\) — {{ $t('stg.time') }}
          </p>
          <p>
            \(u_1\) - {{ $t('stg.linearDensityOfDividingCells') }}
            \(u_2\) - {{ $t('stg.linearDensityOfNormalCells') }}
            \(u_3\) - {{ $t('stg.linearDensityOfDeadCells') }}
          </p>
        </div>
        <div class="
          mb-6 p-4 rounded-2xl backdrop-blur-sm shadow-sm
          bg-white/70 text-gray-800
          dark:bg-gray-800/50 dark:text-gray-200
        ">
          <h2 class="text-xl font-semibold mb-3 text-indigo-600 dark:text-indigo-400">
            Метод решения
          </h2>
          <p>
            Для численного решения используется <strong>метод рунге-кутта 4-го порядка</strong>.
          </p>
        </div>

        <div class="
          mb-6 p-4 rounded-2xl backdrop-blur-sm shadow-sm
          bg-white/70 text-gray-800
          dark:bg-gray-800/50 dark:text-gray-200
        ">
          <h2 class="text-xl font-semibold mb-3 text-purple-600 dark:text-purple-400">
            Физическая интерпретация
          </h2>
        </div>

        <form @submit.prevent="solve" class="space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.model') }}
              </label>
              <select v-model="params.method"
                      class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              >
                <option value="withdiffusion">{{ $t('stg.withDiffusion') }}</option>
                <option value="withoutdiffusion">{{ $t('stg.withoutDiffusion') }}</option>
              </select>
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.initialTumorDensity') }}
              </label>
              <input
                  v-model.number="params.u10"
                  type="number"
                  step="1.0"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.initialDensityOfHealthyCells') }}
              </label>
              <input
                  v-model.number="params.u20"
                  type="number"
                  step="1"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <!-- a parameter -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.initialFractionOfDeadCells') }}
              </label>
              <input
                  v-model.number="params.u30"
                  type="number"
                  step="1.0"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <!--  -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.initialMomentOfTime') }}
              </label>
              <input
                  v-model.number="params.t0"
                  type="number"
                  step="1.0"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <!-- left_bc -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.finalMomentOfTime') }}
              </label>
              <input
                  v-model.number="params.t_end"
                  type="number"
                  step="0.1"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <!-- right_bc -->
            <div class="space-y-2 md:col-span-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('stg.timeStep') }}
              </label>
              <input
                  v-model.number="params.h"
                  type="number"
                  step="0.1"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('stg.theRateOfTumorCellProliferation') }}
            </label>
            <input
                v-model.number="params.mu1"
                type="number"
                step="0.1"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('stg.theRateOfHealthyCellRegenerationGrowth') }}
            </label>
            <input
                v-model.number="params.mu2"
                type="number"
                step="0.1"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('stg.theRateOfTumorCellDeathDueToDeadTissue') }}
            </label>
            <input
                v-model.number="params.gamma1"
                type="number"
                step="0.1"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('stg.deathOfHealthyCellsDueToTumor') }}
            </label>
            <input
                v-model.number="params.gamma2"
                type="number"
                step="0.1"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('stg.deathOfHealthyCellsDueToNecrosis') }}
            </label>
            <input
                v-model.number="params.gamma3"
                type="number"
                step="0.1"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <!-- Submit Button -->
          <button
              type="submit"
              :disabled="loading"
              :class="[
              'w-full py-4 px-6 rounded-2xl font-semibold text-white text-lg transition-all duration-300 shadow-lg hover:shadow-xl',
              loading
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 transform hover:scale-[1.02] active:scale-[0.98]'
            ]"
          >
            <span v-if="loading" class="flex items-center justify-center gap-2">
              <svg class="animate-spin w-5 h-5" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              {{ $t('stg.calculating') }}
            </span>
            <span v-else>{{ $t('stg.solveTheEquation') }}</span>
          </button>
        </form>

        <!-- Error Message -->
        <div v-if="error" class="mt-6 p-4 rounded-2xl bg-red-100 border border-red-300 text-red-700 animate-fade-in">
          <p class="font-semibold">{{ $t('stg.error') }}</p>
          <p class="text-sm">{{ error }}</p>
        </div>

        <!-- Results -->
        <div v-if="result && !loading" class="mt-8 space-y-6 animate-fade-in">
          <div class="p-6 rounded-2xl bg-gradient-to-br from-green-100 to-emerald-200 dark:from-emerald-900 dark:to-emerald-700">
            <h2 class="text-xl font-bold mb-4 flex items-center gap-2 text-green-700 dark:text-green-400">
              <span class="inline-block w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
              {{ $t('stg.resultsOfTheSolution') }}
            </h2>
          </div>

          <!-- Charts -->
          <div class="space-y-6">
            <div v-if="result.img_line" class="
              p-4 rounded-2xl bg-white shadow-md dark:bg-gray-700/30
            ">
              <img
                  :src="result.img_line"
                  alt="График решения"
                  class="w-full h-auto rounded-xl"
              />
            </div>

            <div v-if="result.img_heat" class="
              p-4 rounded-2xl bg-white shadow-md dark:bg-gray-700/30
            ">
              <img
                  :src="result.img_heat"
                  alt="Тепловая карта"
                  class="w-full h-auto rounded-xl"
              />
            </div>
          </div>
        </div>
      </div>

    </div>
</template>

<script setup>
import {ref, computed, onMounted, onUpdated, watch, nextTick} from "vue";
import axios from "axios";
import {useI18n} from "vue-i18n";
import {baseUrl} from "@/config.js";

const { locale } = useI18n()
const language = ref(locale.value)
const isDark = ref(false);

const params = ref({
  u10: 1.0,
  u20: 1.0,
  u30: 1.0,
  t0: 0.0,
  t_end: 10.0,
  h: 0.1,
  mu1: 1.5,
  mu2: 1.5,
  gamma1: 1.5,
  gamma2: 1.5,
  gamma3: 1.5,
  method: "withdiffusion",
});

const result = ref(null);
const error = ref("");
const loading = ref(false);


const setThemeClass = (dark) => {
  document.documentElement.classList.toggle('dark', dark)
}

onMounted(() => {
  const savedTheme = localStorage.getItem('theme')
  isDark.value = savedTheme === 'dark'
  setThemeClass(isDark.value)
})

watch(isDark, (val) => {
  localStorage.setItem('theme', val ? 'dark' : 'light')
  setThemeClass(val)
})

watch(language, (lang) => {
  locale.value = lang
  localStorage.setItem('lang', lang)
})

// Format array for display
const formatArray = (arr) => {
  if (!arr) return "[]";
  return arr.map(v => {
    const n = Number(v);
    return isFinite(n) ? n.toFixed(4) : "NaN";
  });
}


async function solve() {
  result.value = null;
  error.value = "";
  loading.value = true;

  try {
    const res = await axios.post(`${baseUrl}/api/stg/solve`, params.value);
    result.value = res.data;
  } catch (err) {
    error.value = err.response?.data?.detail || err.message;
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  if (window.MathJax) window.MathJax.typesetPromise()
})

onUpdated(() => {
  if (window.MathJax) window.MathJax.typesetPromise()
})

</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

* {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in {
  animation: fade-in 0.5s ease-out;
}
</style>