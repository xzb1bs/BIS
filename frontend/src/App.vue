<template>
  <div class="app-shell">
    <div class="background"></div>
    <header class="topbar">
      <div class="brand" @click="router.push('/')">
        <img src="/favicon.ico" alt="Logo" class="brand-logo" />
        <span class="brand-name">Haircut that you wish</span>
      </div>

      <nav class="nav">
        <router-link to="/" class="nav-link">{{ t('nav.home') }}</router-link>
        <router-link to="/barbers" class="nav-link">{{ t('nav.barbers') }}</router-link>
        <router-link v-if="isAuthenticated" to="/dashboard" class="nav-link">AI</router-link>
        <router-link v-if="isAuthenticated" to="/haircuts" class="nav-link">{{ t('nav.haircuts') }}</router-link>
        <router-link v-if="isAuthenticated" to="/bookings/my" class="nav-link">{{ t('nav.bookings') }}</router-link>
        <router-link v-if="isAuthenticated" to="/profile" class="nav-link">{{ t('nav.profile') }}</router-link>
      </nav>

      <div class="topbar-actions">
        <div class="lang-switch">
          <button 
            :class="['pill', locale === 'ru' ? 'active' : '']"
            @click="setLang('ru')"
          >RU</button>
          <button 
            :class="['pill', locale === 'kk' ? 'active' : '']"
            @click="setLang('kk')"
          >KZ</button>
          <button 
            :class="['pill', locale === 'en' ? 'active' : '']"
            @click="setLang('en')"
          >EN</button>
        </div>

        <div v-if="isAuthenticated" class="auth-actions">
          <button class="pill outline" @click="handleLogout">{{ t('nav.logout') }}</button>
        </div>
        <div v-else class="auth-actions">
          <router-link to="/login" class="pill outline">{{ t('nav.login') }}</router-link>
          <router-link to="/register" class="pill solid">{{ t('nav.register') }}</router-link>
        </div>
      </div>
    </header>

    <main class="page">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getToken, logout } from './services/api'
import { useI18n } from './i18n'

const router = useRouter()
const token = ref(null)
const { t, locale, setLocale } = useI18n()

const isAuthenticated = computed(() => !!token.value)

const checkAuth = () => {
  token.value = getToken()
}

const handleLogout = () => {
  logout()
  token.value = null
  router.push('/login')
}

const setLang = (value) => {
  setLocale(value)
}

onMounted(() => {
  checkAuth()
  router.afterEach(() => {
    checkAuth()
  })
})
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  background: #1b0b0b;
  color: #0f172a;
  min-height: 100vh;
}

a {
  color: inherit;
}

.app-shell {
  position: relative;
  min-height: 100vh;
  padding: 20px 18px 32px;
}

.background {
  position: fixed;
  inset: 0;
  background: #fdf6f0; /* простой тёплый фон без градиента */
  z-index: 0;
}

.topbar {
  position: sticky;
  top: 0;
  z-index: 10;
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 18px;
  padding: 14px 18px;
  background: rgba(15, 23, 42, 0.72);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 18px;
  box-shadow: 0 12px 30px rgba(0,0,0,0.35);
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  color: #fff;
}

.brand-name {
  font-weight: 700;
  font-size: 1rem;
}

.brand-logo {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  box-shadow: 0 10px 25px rgba(248, 113, 113, 0.45);
}

.nav {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  justify-content: center;
}

.nav-link {
  padding: 10px 14px;
  border-radius: 12px;
  color: #cbd5e1;
  text-decoration: none;
  font-weight: 600;
  transition: background 0.2s ease, color 0.2s ease;
}

.nav-link.router-link-active,
.nav-link:hover {
  background: rgba(255,255,255,0.12);
  color: #fff;
}

.topbar-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  justify-content: flex-end;
  flex-wrap: wrap;
}

.lang-switch {
  display: flex;
  gap: 6px;
  background: rgba(255,255,255,0.06);
  padding: 4px;
  border-radius: 12px;
}

.pill {
  border: none;
  background: transparent;
  color: #e2e8f0;
  padding: 8px 12px;
  border-radius: 10px;
  font-weight: 700;
  text-decoration: none;
  cursor: pointer;
  transition: all 0.2s ease;
}

.pill.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.35);
}

.pill.outline {
  border: 1px solid rgba(255,255,255,0.3);
}

.pill.solid {
  background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
  color: #fff;
  box-shadow: 0 8px 20px rgba(22, 163, 74, 0.35);
}

.pill:hover {
  transform: translateY(-1px);
}

.page {
  position: relative;
  z-index: 1;
  max-width: 1200px;
  margin: 22px auto 0 auto;
}

.card {
  background: #fff;
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 18px 50px rgba(15, 23, 42, 0.18);
  border: 1px solid #e2e8f0;
}

h2 {
  color: #0f172a;
}

button, input, select, textarea {
  font-family: inherit;
}

label {
  display: block;
  margin: 16px 0 6px;
  font-weight: 600;
  color: #0f172a;
}

input, select, textarea {
  width: 100%;
  padding: 12px 14px;
  border-radius: 10px;
  border: 1px solid #e2e8f0;
  background: #fff;
  transition: border 0.2s ease, box-shadow 0.2s ease;
}

input:focus, select:focus, textarea:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102,126,234,0.2);
}

button[type="submit"], .btn-submit {
  width: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  font-weight: 700;
  margin-top: 18px;
  padding: 14px;
  font-size: 1rem;
  border-radius: 10px;
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

button[type="submit"]:hover, .btn-submit:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 24px rgba(102, 126, 234, 0.35);
}

.msg {
  margin-top: 12px;
  padding: 12px 14px;
  border-radius: 10px;
  font-size: 0.95rem;
  line-height: 1.5;
}

.msg.success {
  background: #d1fae5;
  border: 1px solid #34d399;
  color: #065f46;
}

.msg.error {
  background: #fee2e2;
  border: 1px solid #f87171;
  color: #991b1b;
}

@media (max-width: 960px) {
  .topbar {
    grid-template-columns: 1fr;
    justify-items: flex-start;
  }
  .nav {
    justify-content: flex-start;
  }
  .topbar-actions {
    width: 100%;
    justify-content: space-between;
  }
}
</style>


