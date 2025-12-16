<template>
  <div class="card">
    <h2>Вход</h2>
    <form @submit.prevent="submit">
      <label>Электронная почта</label>
      <input v-model.trim="form.email" type="email" required />

      <label>Пароль</label>
      <input v-model.trim="form.password" type="password" required />

      <button type="submit">Войти</button>
    </form>
    <div v-if="message" class="msg" :class="messageClass">{{ message }}</div>
  </div>
  <p class="link-text">Нет аккаунта? <router-link to="/register">Зарегистрируйтесь</router-link></p>
  <p class="api-info">API: {{ apiBase }}</p>
  <p v-if="health" class="api-info">Health: {{ health.status }}</p>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { loginUser, api } from '../services/api'

const apiBase = "http://127.0.0.1:8000"
const form = reactive({ email: '', password: '' })
const message = ref('')
const messageClass = ref('')
const health = ref(null)

onMounted(async () => {
  try {
    const { data } = await api.get('/health')
    health.value = data
  } catch (e) {
    // ignore
  }
})

import { useRouter } from 'vue-router'

const router = useRouter()

async function submit() {
  message.value = ''
  try {
    const res = await loginUser(form)
    message.value = res.message
    messageClass.value = 'success msg'
    setTimeout(() => {
      router.push('/dashboard')
    }, 1000)
  } catch (err) {
    const detail = err?.response?.data?.detail || 'Ошибка входа'
    message.value = detail
    messageClass.value = 'error msg'
  }
}
</script>

<style scoped>
.link-text {
  margin-top: 20px;
}

.api-info {
  margin-top: 8px;
  font-size: 0.8rem;
  color: rgba(255, 255, 255, 0.8) !important;
}
</style>



