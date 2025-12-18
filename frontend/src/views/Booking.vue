<template>
  <div class="booking">
    <div class="card">
      <h2>{{ t('bookingPage.title') }}</h2>
      <form @submit.prevent="submitBooking">
        <label>{{ t('bookingPage.selectHaircut') }}</label>
        <select v-model.number="form.haircut" required>
          <option value="">{{ t('bookingPage.selectHaircut') }}</option>
          <option 
            v-for="haircut in haircuts" 
            :key="haircut.id" 
            :value="haircut.id"
          >
            {{ haircut.name }}
          </option>
        </select>

        <label>{{ t('bookingPage.selectBarber') }}</label>
        <select v-model="form.barber_name" required>
          <option value="">{{ t('bookingPage.selectBarber') }}</option>
          <option 
            v-for="barber in barbers" 
            :key="barber.id" 
            :value="barber.name"
          >
            {{ barber.name }} — {{ barber.speciality }}
          </option>
        </select>

        <label>{{ t('bookingPage.date') }}</label>
        <input 
          v-model="form.date" 
          type="date" 
          :min="minDate"
          required
        />

        <label>{{ t('bookingPage.time') }}</label>
        <input 
          v-model="form.time" 
          type="time" 
          required
        />

        <button type="submit" :disabled="loading">
          {{ loading ? t('bookingPage.submitting') : t('bookingPage.submit') }}
        </button>
      </form>

      <div v-if="message" class="msg" :class="messageClass">
        {{ message }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getHaircuts, createBooking, getBarbers } from '../services/api'
import { useI18n } from '../i18n'

const route = useRoute()
const router = useRouter()
const { t } = useI18n()

const form = reactive({
  haircut: null,
  barber_name: '',
  date: '',
  time: ''
})

const haircuts = ref([])
const barbers = ref([])
const loading = ref(false)
const message = ref('')
const messageClass = ref('')

const minDate = new Date().toISOString().split('T')[0]

const loadHaircuts = async () => {
  try {
    const data = await getHaircuts()
    haircuts.value = Array.isArray(data) ? data : (data.results || [])

    // If haircut ID is in query params, select it
    const haircutId = route.query.haircut
    if (haircutId) {
      form.haircut = parseInt(haircutId)
    }
  } catch (error) {
    console.error('Error loading haircuts:', error)
    alert(t('common.error'))
  }
}

const loadBarbers = async () => {
  try {
    const data = await getBarbers()
    barbers.value = Array.isArray(data) ? data : (data.results || [])

    const barberName = route.query.barber
    if (barberName) {
      form.barber_name = barberName
    }
  } catch (error) {
    console.error('Error loading barbers:', error)
  }
}

const submitBooking = async () => {
  message.value = ''
  loading.value = true
  
  try {
    await createBooking({
      haircut: form.haircut,
      barber_name: form.barber_name,
      date: form.date,
      time: form.time
    })
    
    message.value = t('bookingPage.success')
    messageClass.value = 'success'
    
    setTimeout(() => {
      router.push('/bookings/my')
    }, 1500)
  } catch (error) {
    message.value = error?.response?.data?.detail || t('bookingPage.error')
    messageClass.value = 'error'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadHaircuts()
  loadBarbers()
})
</script>

<style scoped>
.booking {
  width: 100%;
  max-width: 600px;
  margin: 0 auto;
}

.selected-haircut {
  display: flex;
  gap: 20px;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 12px;
  margin-bottom: 24px;
}

.haircut-preview {
  width: 120px;
  height: 120px;
  object-fit: cover;
  border-radius: 8px;
}

.selected-haircut h3 {
  margin: 0 0 8px 0;
  color: #333;
}

.selected-haircut p {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
}

select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  font-size: 1rem;
  font-family: inherit;
}

select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}
</style>

