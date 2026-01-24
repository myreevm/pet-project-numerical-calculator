<template>
    <div class="container mx-auto px-4 py-8 md:py-12 max-w-4xl">
      <!-- Header with Theme Toggle -->
      <div class="flex justify-between items-center mb-8">
        <div class="flex items-center gap-3">
          <svg class="w-8 h-8 text-blue-600 dark:text-blue-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
          </svg>
          <h1 class="text-2xl md:text-3xl font-bold text-gray-800 dark:text-white">
            {{ $t('wastewater.numericalModelingOfWastewaterTreatment') }}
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
            {{ $t('wastewater.statementOfTheProblem') }}
          </h2>
          <p>
            {{ $t('wastewater.aSystemOfDifferentialEquationsIsConsidered') }}
          </p>

          <p class="text-center my-4 font-mono text-lg italic" v-if="params.method === 'mono'">
            \(
            \begin{cases}
            \dfrac{dX}{dt} = \dfrac{\mu_m L}{K_L + L}, \\[6pt]
            \dfrac{dL}{dt} = -\dfrac{1}{Y}\,\dfrac{\mu_m L}{K_L + L}, \\[6pt]
            X(0) = X^0,\quad L(0) = L^0
            \end{cases}
            \)
          </p>
          <p class="text-center my-4 font-mono text-lg italic" v-else-if="params.method === 'herbert'">
            \(
            \begin{cases}
            \dfrac{dX}{dt} = \dfrac{\mu_m L}{K_L + L} - bX, \\[6pt]
            \dfrac{dL}{dt} = -\dfrac{1}{Y}\,\dfrac{\mu_m L}{K_L + L}, \\[6pt]
            X(0) = X^0,\quad L(0) = L^0
            \end{cases}
            \)
          </p>
          <p class="text-center my-4 font-mono text-lg italic" v-else-if="params.method === 'haldane'">
            \(
            \begin{cases}
            \dfrac{dX}{dt} = \dfrac{\mu_m L}{K_L + L + \frac{L^2}{K_i}}, \\[6pt]
            \dfrac{dL}{dt} = -\dfrac{1}{Y}\,\dfrac{\mu_m L}{K_L + L + \frac{L^2}{K_i}}, \\[6pt]
            X(0) = X^0,\quad L(0) = L^0
            \end{cases}
            \)
          </p>
          <p>
            Здесь \(t > 0\) — время, сут.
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
                {{ $t('wastewater.model') }}
              </label>
              <select v-model="params.method"
                      class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              >
                <option value="mono">{{ $t('wastewater.classicMonoModel') }}</option>
                <option value="herbert">{{ $t('wastewater.herbertModel') }}</option>
                <option value="haldane">{{ $t('wastewater.haldaneModel') }}</option>

              </select>

            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('wastewater.lengthOfTime') }}
              </label>
              <input
                  v-model.number="params.T"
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
                {{ $t('wastewater.numberOfTimePartitions') }}
              </label>
              <input
                  v-model.number="params.N"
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
                {{ $t('wastewater.growthRate') }}
              </label>
              <input
                  v-model.number="params.mu_m"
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
                {{ $t('wastewater.saturation') }}
              </label>
              <input
                  v-model.number="params.K_L"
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
                {{ $t('wastewater.exitCoefficient') }}
              </label>
              <input
                  v-model.number="params.Y"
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
                {{ $t('wastewater.initialConcentrationOfMicroorganisms') }}
              </label>
              <input
                  v-model.number="params.X0"
                  type="number"
                  step="0.1"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
          </div>

          <!-- f_expr -->
          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('wastewater.initialSubstrateConcentration') }}
            </label>
            <input
                v-model.number="params.L0"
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
              {{ $t('wastewater.calculating') }}
            </span>
            <span v-else>{{ $t('wastewater.solveTheEquation') }}</span>
          </button>
        </form>

        <!-- Error Message -->
        <div v-if="error" class="mt-6 p-4 rounded-2xl bg-red-100 border border-red-300 text-red-700 animate-fade-in">
          <p class="font-semibold">{{ $t('wastewater.error') }}</p>
          <p class="text-sm">{{ error }}</p>
        </div>

        <!-- Results -->
        <div v-if="result && !loading" class="mt-8 space-y-6 animate-fade-in">
          <div class="p-6 rounded-2xl bg-gradient-to-br from-green-100 to-emerald-200 dark:from-emerald-900 dark:to-emerald-700">
            <h2 class="text-xl font-bold mb-4 flex items-center gap-2 text-green-700 dark:text-green-400">
              <span class="inline-block w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
              {{ $t('wastewater.resultsOfTheSolution') }}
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
  T: 1.0,
  N: 100,
  mu_m: 5.0,
  K_L: 10.0,
  Y: 0.5,
  X0: 0.0,
  L0: 1.5,
  method: "mono",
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
    const res = await axios.post(`${baseUrl}/api/wastewater/solve`, params.value);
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