<template>
  <div class="card">
    <h2>Регистрация</h2>
    <form @submit.prevent="submit">
      <label>Имя</label>
      <input v-model.trim="form.name" type="text" required />

      <label>Электронная почта</label>
      <input v-model.trim="form.email" type="email" required />

      <label>Пароль</label>
      <input v-model.trim="form.password" type="password" required minlength="6" />

      <label>Пол </label>
      <select v-model="form.gender">
        <option value="">—</option>
        <option value="Male">Мужской</option>
        <option value="Female">Женский</option>
      </select>

      <label>Возраст</label>
      <input v-model.number="form.age" type="number" min="0" placeholder="Возраст" />

      <label>Локация</label>
      <input v-model.trim="form.location" type="text" placeholder="Город" />

      <button type="submit">Создать аккаунт</button>
    </form>
    <div v-if="message" class="msg" :class="messageClass">{{ message }}</div>
  </div>
  <p class="link-text">Уже есть аккаунт? <router-link to="/login">Войдите</router-link></p>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { registerUser } from '../services/api'

const router = useRouter()
const form = reactive({ name: '', email: '', password: '', gender: '', age: null, location: '' })
const message = ref('')
const messageClass = ref('')

async function submit() {
  message.value = ''
  try {
    const payload = {
      name: form.name,
      email: form.email,
      password: form.password,
      ...(form.gender ? { gender: form.gender } : {}),
      ...(form.age != null && form.age !== '' ? { age: form.age } : {}),
      ...(form.location ? { location: form.location } : {})
    }
    const res = await registerUser(payload)
    message.value = res.message
    messageClass.value = 'success msg'
    setTimeout(() => {
      router.push('/login')
    }, 1500)
  } catch (err) {
    const detail = err?.response?.data?.detail || 'Ошибка регистрации'
    message.value = detail
    messageClass.value = 'error msg'
  }
}
</script>

<style scoped>
.link-text {
  margin-top: 20px;
}
</style>



