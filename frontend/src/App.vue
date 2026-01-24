<template>
  <div class="min-h-screen flex flex-col bg-gray-100 dark:bg-gray-900 transition-colors duration-300">
    <!-- === Header === -->
    <header class="py-4 shadow-md bg-indigo-600 text-white dark:bg-indigo-700 transition-colors">
      <div class="container mx-auto flex justify-between items-center px-4 md:px-6">
        <h1 class="text-2xl font-bold">{{ $t('menu.title') }}</h1>

        <!-- Burger button (mobile) -->
        <button
            @click="toggleMobileMenu"
            class="md:hidden p-2 rounded-lg hover:bg-indigo-500 transition"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                  d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>

        <nav class="space-x-6 hidden md:flex items-center">
          <RouterLink to="/">{{ $t('menu.home') }}</RouterLink>
          <RouterLink to="/about">{{ $t('menu.about') }}</RouterLink>
          <RouterLink to="/contacts">{{ $t('menu.contacts') }}</RouterLink>

          <button
              @click="toggleTheme"
              class="p-2 rounded-lg hover:bg-indigo-500 transition"
              :title="isDark ? 'Светлая тема' : 'Темная тема'"
          >

            <svg v-if="isDark" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                    d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>

            <svg v-else class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                    d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
            </svg>
          </button>
        </nav>

        <select
            v-model="language"
            class="ml-4 px-2 py-1 rounded-md border bg-white text-gray-700
               dark:bg-gray-700 dark:text-white dark:border-gray-600"
        >
          <option value="ru">Русский</option>
          <option value="en">English</option>
        </select>
      </div>
    </header>

    <!-- Mobile menu -->
    <div
        v-if="isMobileMenuOpen"
        class="md:hidden bg-indigo-600 dark:bg-indigo-700 text-white px-6 py-4 space-y-4"
    >
      <RouterLink @click="isMobileMenuOpen = false" to="/" class="block">
        {{ $t('menu.home') }}
      </RouterLink>

      <RouterLink @click="isMobileMenuOpen = false" to="/about" class="block">
        {{ $t('menu.about') }}
      </RouterLink>

      <RouterLink @click="isMobileMenuOpen = false" to="/contacts" class="block">
        {{ $t('menu.contacts') }}
      </RouterLink>

      <!-- Theme -->
      <button
          @click="toggleTheme"
          class="flex items-center gap-2 mt-2"
      >
        <span>{{ isDark ? $t('menu.lightTheme') : $t('menu.darkTheme') }}</span>
      </button>

    </div>


    <!-- Main -->
    <main class="flex-1 container mx-auto p-6 text-gray-900 dark:text-gray-100 transition-colors">
      <RouterView />
    </main>

    <!-- Footer -->
    <footer class="py-4 text-center text-sm bg-gray-200 text-gray-600 dark:bg-gray-800 dark:text-gray-400 transition-colors">
      © 2025 NumMethods Solver
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, watch , provide} from 'vue'
import { RouterView, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'

const { locale } = useI18n()
const language = ref(locale.value)
const isDark = ref(false)
const isMobileMenuOpen = ref(false)

const toggleMobileMenu = () => {
  isMobileMenuOpen.value = !isMobileMenuOpen.value
}

const setThemeClass = (dark) => {
  document.documentElement.classList.toggle('dark', dark)
}

const toggleTheme = () => {
  isDark.value = !isDark.value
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


</script>