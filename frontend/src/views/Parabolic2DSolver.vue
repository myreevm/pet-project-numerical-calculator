<template>
    <div class="container mx-auto px-4 py-8 md:py-12 max-w-4xl">
      <!-- Header with Theme Toggle -->
      <div class="flex justify-between items-center mb-8">
        <div class="flex items-center gap-3">
          <svg class="w-8 h-8 text-blue-600 dark:text-blue-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
          </svg>
          <h1 class="text-2xl md:text-3xl font-bold text-gray-800 dark:text-white">
            {{ $t('parabolic2d.solutionOf2DParabolicEquation') }}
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
            {{ $t('parabolic2d.statementOfTheProblem') }}
          </h2>
          <p>
            {{ $t('parabolic2d.a2dParabolicEquationIsConsidered') }}
          </p>
          <p class="text-center my-4 font-mono text-lg italic">
            \(\frac{\partial u}{\partial t} = \frac{\partial^2u}{\partial x^2} + \frac{\partial^2u}{\partial y^2} + f(x, y, t), \quad 0 < x < L_1, \quad 0 < y < L_2, \quad 0 < t < T\)
          </p>
          <p>
            {{ $t('parabolic2d.withInitialCondition') }}
          </p>
          <p class="text-center my-4 font-mono text-lg italic">
            \(u(x, y, 0) = u_0(x, y), \quad 0 < x < L_1, \quad 0 < y < L_2 \)
          </p>
          <p>
            {{ $t('parabolic2d.withBoundaryConditions') }}
          </p>
          <p class="text-center my-4 font-mono text-lg italic">
            \(u(0, y, t) = \mu_1(y, t), \quad u(L_1, y, t) = \mu_2(y, t), \quad 0 < y < L_2, \quad 0 < t < T \)
            \(u(x, 0, t) = \mu_3(x, t), \quad u(x, L_2, t) = \mu_4(x, t), \quad 0 < x < L_1, \quad 0 < t < T \)
          </p>
          <p>
            Здесь \(a > 0\) — коэффициент теплопроводности (или аналогичный параметр в физической постановке),
            \(f(x)\) — правая часть, задающая распределение источников.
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
            Для численного решения используется <strong>метод конечных разностей</strong>.
            Вторая производная аппроксимируется по схеме:
          </p>
          <p class="text-center my-4 font-mono text-lg italic">
            \(\frac{\partial^2u}{\partial x^2} \approx \frac{u_{i+1} - 2u_i + u_{i-1}}{h^2}\),
          </p>
          <p>
            где \(h = \frac{L}{M}\) — шаг сетки.
            В результате получаем систему линейных алгебраических уравнений, решаемую методом прогонки.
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
          <p>
            Уравнение теплопроводности описывает установившееся распределение температуры,
            электрического потенциала или концентрации вещества в однородной среде.
            Заданные граничные условия определяют значение функции \(u(x)\) на концах области.
          </p>
        </div>

        <form @submit.prevent="solve" class="space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <!-- L parameter -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.lengthOfTime') }}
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

            <!-- L parameter -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.lengthOfDomain_x') }}
              </label>
              <input
                  v-model.number="params.Lx"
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
                {{ $t('parabolic2d.lengthOfDomain_y') }}
              </label>
              <input
                  v-model.number="params.Ly"
                  type="number"
                  step="1.0"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <!-- M parameter -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.numberOfTimePartitions') }}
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

            <!-- N parameter -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.numberOfDomainPartitions_x') }}
              </label>
              <input
                  v-model.number="params.Mx"
                  type="number"
                  step="1"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.numberOfDomainPartitions_y') }}
              </label>
              <input
                  v-model.number="params.My"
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
                {{ coeffLabel }}
              </label>
              <input
                  v-model.number="params.a"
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
                {{ $t('parabolic2d.typeOfCoefficient') }}
              </label>

              <label class="flex items-center gap-2">
                <input
                    type="radio"
                    value="constant"
                    v-model="params.coeffType"
                />
                {{ $t('parabolic2d.constantCoefficient') }}
              </label>

              <label class="flex items-center gap-2">
                <input
                    type="radio"
                    value="variable"
                    v-model="params.coeffType"
                />
                {{ $t('parabolic2d.variableCoefficient') }}
              </label>
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.initialCondition') }}
              </label>
              <input
                  v-model="params.init_cond"
                  type="text"
                  placeholder="cos(x)"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div><br>

            <!-- left_bc -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.leftBoundaryCondition') }}
              </label>
              <input
                  v-model="params.left_bc"
                  type="text"
                  placeholder="bcPlaceholder(params.leftBcType)"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.typeOfBoundaryCondition') }}
              </label>

              <label class="flex items-center gap-2">
                <input type="radio" value="dirichlet" v-model="params.leftBcType" />
                {{ $t('parabolic2d.dirichlet') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" value="neumann" v-model="params.leftBcType" />
                {{ $t('parabolic2d.neumann') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" value="robin" v-model="params.leftBcType" />
                {{ $t('parabolic2d.robin') }}
              </label>
            </div>

            <!-- right_bc -->
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.rightBoundaryCondition') }}
              </label>
              <input
                  v-model="params.right_bc"
                  type="text"
                  placeholder="x^2"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
            <div class="space-y-2">
              <label class="flex items-center gap-2">
                {{ $t('parabolic2d.typeOfBoundaryCondition') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice2" value="">
                {{ $t('parabolic2d.dirichlet') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice2" value="">
                {{ $t('parabolic2d.neumann') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice2" value="">
                {{ $t('parabolic2d.robin') }}
              </label>
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.bottomBoundaryCondition') }}
              </label>
              <input
                  v-model="params.bottom_bc"
                  type="text"
                  placeholder="x"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.typeOfBoundaryCondition') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice3" value="">
                {{ $t('parabolic2d.dirichlet') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice3" value="">
                {{ $t('parabolic2d.neumann') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice3" value="">
                {{ $t('parabolic2d.robin') }}
              </label>
            </div>

            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.topBoundaryCondition') }}
              </label>
              <input
                  v-model="params.top_bc"
                  type="text"
                  placeholder="x*2"
                  class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
              />
            </div>
            <div class="space-y-2">
              <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
                {{ $t('parabolic2d.typeOfBoundaryCondition') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice4" value="">
                {{ $t('parabolic2d.dirichlet') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice4" value="">
                {{ $t('parabolic2d.neumann') }}
              </label>
              <label class="flex items-center gap-2">
                <input type="radio" name="choice4" value="">
                {{ $t('parabolic2d.robin') }}
              </label>
            </div>

          </div>

          <!-- f_expr -->
          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('parabolic2d.rightHandSideFunction') }}
            </label>
            <input
                v-model="params.f_expr"
                type="text"
                placeholder="sin(pi*x)"
                class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            />
          </div>

          <div class="space-y-2">
            <label class="block text-sm font-semibold text-gray-700 dark:text-gray-300">
              {{ $t('parabolic2d.method') }}
            </label>
            <select v-model="params.method"
                    class="w-full px-4 py-3 rounded-2xl transition-all duration-300
                        bg-white text-gray-900 border border-gray-300
                        focus:outline-none focus:ring-2 focus:ring-blue-500
                        dark:bg-gray-800 dark:text-white dark:border-gray-600"
            >
              <option value="explicit">{{ $t('parabolic2d.explicitScheme') }}</option>
              <option value="LODS">{{ $t('parabolic2d.locally1DScheme') }}</option>
              <option value="ADI">{{ $t('parabolic2d.alternatingDirectionsMethod') }}</option>

            </select>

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
              {{ $t('parabolic2d.calculating') }}
            </span>
            <span v-else>{{ $t('parabolic2d.solveTheEquation') }}</span>
          </button>
        </form>

        <!-- Error Message -->
        <div v-if="error" class="mt-6 p-4 rounded-2xl bg-red-100 border border-red-300 text-red-700 animate-fade-in">
          <p class="font-semibold">{{ $t('parabolic2d.error') }}</p>
          <p class="text-sm">{{ error }}</p>
        </div>

        <!-- Results -->
        <div v-if="result && !loading" class="mt-8 space-y-6 animate-fade-in">
          <div class="p-6 rounded-2xl bg-gradient-to-br from-green-100 to-emerald-200 dark:from-emerald-900 dark:to-emerald-700">
            <h2 class="text-xl font-bold mb-4 flex items-center gap-2 text-green-700 dark:text-green-400">
              <span class="inline-block w-2 h-2 bg-green-500 rounded-full animate-pulse"></span>
              {{ $t('parabolic2d.resultsOfTheSolution') }}
            </h2>

          </div>

          <!-- Charts -->
          <div class="space-y-6">
            <div v-if="result.img_line1" class="
              p-4 rounded-2xl bg-white shadow-md dark:bg-gray-700/30
            ">
              <img
                  :src="result.img_line1"
                  alt="График решения"
                  class="w-full h-auto rounded-xl"
              />
            </div>

            <div v-if="result.img_line2" class="
              p-4 rounded-2xl bg-white shadow-md dark:bg-gray-700/30
            ">
              <img
                  :src="result.img_line2"
                  alt="График решения"
                  class="w-full h-auto rounded-xl"
              />
            </div>

            <div v-if="result.img_line3" class="
              p-4 rounded-2xl bg-white shadow-md dark:bg-gray-700/30
            ">
              <img
                  :src="result.img_line3"
                  alt="График решения"
                  class="w-full h-auto rounded-xl"
              />
            </div>
          </div>
        </div>
      </div>

    </div>
</template>

<script setup>
import {ref, computed, onMounted, onUpdated, watch} from "vue";
import axios from "axios";
import {useI18n} from "vue-i18n";
import {baseUrl} from "@/config.js";

const { locale } = useI18n()
const language = ref(locale.value)
const isDark = ref(false);

const params = ref({
  T: 1.0,
  Lx: 10.0,
  Ly: 10.0,
  N: 100,
  Mx: 20,
  My: 20,
  a: 1.0,
  coeffType: 'constant',
  init_cond: "sin(x)",
  left_bc: "3.0",
  right_bc: "5.0",
  bottom_bc: "0.0",
  top_bc: "0.0",
  leftBcType: 'dirichlet',
  rightBcType: 'dirichlet',
  bottomBcType: 'dirichlet',
  topBcType: 'dirichlet',
  f_expr: "sin(pi*x)",
  method: "explicit",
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
    const res = await axios.post(`${baseUrl}/api/parabolic2d/solve`, params.value);
    result.value = res.data;
  } catch (err) {
    error.value = err.response?.data?.detail || err.message;
  } finally {
    loading.value = false;
  }
}

const bcPlaceholder = (type) => {
  switch (type) {
    case 'dirichlet':
      return 'u = f(x,t)';
    case 'neumann':
      return '∂u/∂n = f(x,t)';
    case 'robin':
      return 'αu + β∂u/∂n = f(x,t)';
    default:
      return '';
  }
};

const coeffLabel = computed(() => {
  return params.value.coeffType === 'constant'
      ? 'Коэффициент (постоянный)'
      : 'Коэффициент (переменный)';
});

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