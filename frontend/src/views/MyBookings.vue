<template>
  <div class="my-bookings">
    <div class="card">
      <h2>{{ t('myBookings.title') }}</h2>
      
      <div v-if="loading" class="loading">{{ t('myBookings.loading') }}</div>
      
      <div v-else-if="bookings.length > 0" class="bookings-list">
        <div 
          v-for="booking in bookings" 
          :key="booking.id" 
          class="booking-item"
        >
          <div class="booking-header">
            <div class="booking-haircut">
              <img 
                v-if="booking.haircut_image" 
                :src="getImageUrl(booking.haircut_image)" 
                :alt="booking.haircut_name"
                class="booking-haircut-image"
              />
              <div class="booking-haircut-info">
                <h3>{{ booking.haircut_name }}</h3>
                <p class="booking-barber">{{ t('myBookings.barber') }}: {{ booking.barber_name }}</p>
              </div>
            </div>
            <div class="booking-status" :class="`status-${booking.status}`">
              {{ getStatusText(booking.status) }}
            </div>
          </div>
          
          <div class="booking-details">
            <div class="booking-detail">
              <strong>{{ t('myBookings.date') }}:</strong> {{ formatDate(booking.date) }}
            </div>
            <div class="booking-detail">
              <strong>{{ t('myBookings.time') }}:</strong> {{ formatTime(booking.time) }}
            </div>
            <div class="booking-detail">
              <strong>{{ t('myBookings.createdAt') }}:</strong> {{ formatDateTime(booking.created_at) }}
            </div>
          </div>
          
          <div class="booking-actions">
            <button 
              v-if="booking.status === 'pending' || booking.status === 'confirmed'"
              @click="cancelBooking(booking.id)" 
              class="btn-cancel"
              :disabled="cancelling === booking.id"
            >
              {{ cancelling === booking.id ? t('myBookings.cancelling') : t('myBookings.cancel') }}
            </button>
          </div>

          <div v-if="booking.status === 'completed'" class="booking-review">
            <ReviewsComponent :haircut-id="booking.haircut" />
          </div>
        </div>
      </div>
      
      <div v-else class="no-bookings">
        <p>{{ t('myBookings.empty') }}</p>
        <router-link to="/bookings/new" class="btn-link">
          {{ t('myBookings.create') }}
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getMyBookings, deleteBooking } from '../services/api'
import { useI18n } from '../i18n'
import ReviewsComponent from '../components/ReviewsComponent.vue'

const bookings = ref([])
const loading = ref(false)
const cancelling = ref(null)
const { t, locale } = useI18n()

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const getImageUrl = (imagePath) => {
  if (!imagePath) return ''
  if (imagePath.startsWith('http')) return imagePath
  return `${apiBase}${imagePath}`
}

const loadBookings = async () => {
  loading.value = true
  try {
    const data = await getMyBookings()
    bookings.value = Array.isArray(data) ? data : (data.results || [])
  } catch (error) {
    console.error('Error loading bookings:', error)
    alert(t('myBookings.loadError'))
  } finally {
    loading.value = false
  }
}

const cancelBooking = async (id) => {
  if (!confirm(t('myBookings.cancelQuestion'))) {
    return
  }
  
  cancelling.value = id
  try {
    await deleteBooking(id)
    await loadBookings()
    alert(t('myBookings.cancelSuccess'))
  } catch (error) {
    alert(error?.response?.data?.detail || t('myBookings.cancelError'))
  } finally {
    cancelling.value = null
  }
}

const getLocaleCode = () => {
  if (locale.value === 'en') return 'en-US'
  if (locale.value === 'kk') return 'kk-KZ'
  return 'ru-RU'
}

const getStatusText = (status) => {
  const key = `myBookings.status.${status}`
  return t(key)
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString(getLocaleCode(), {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const formatTime = (timeString) => {
  if (!timeString) return ''
  return timeString.substring(0, 5)
}

const formatDateTime = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleString(getLocaleCode())
}

onMounted(() => {
  loadBookings()
})
</script>

<style scoped>
.my-bookings {
  width: 100%;
  max-width: 1000px;
  margin: 0 auto;
}

.bookings-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
  margin-top: 24px;
}

.booking-item {
  background: #f8f9fa;
  border-radius: 12px;
  padding: 24px;
  border: 2px solid transparent;
  transition: all 0.3s ease;
}

.booking-item:hover {
  border-color: #667eea;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.booking-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
}

.booking-haircut {
  display: flex;
  gap: 16px;
  flex: 1;
}

.booking-haircut-image {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 8px;
}

.booking-haircut-info h3 {
  margin: 0 0 8px 0;
  color: #333;
}

.booking-barber {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
}

.booking-status {
  padding: 6px 14px;
  border-radius: 16px;
  font-size: 0.85rem;
  font-weight: 600;
  white-space: nowrap;
}

.status-pending {
  background: #fff3cd;
  color: #856404;
}

.status-confirmed {
  background: #d1ecf1;
  color: #0c5460;
}

.status-completed {
  background: #d4edda;
  color: #155724;
}

.status-cancelled {
  background: #f8d7da;
  color: #721c24;
}

.booking-details {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 12px;
  margin-bottom: 20px;
  padding: 16px;
  background: white;
  border-radius: 8px;
}

.booking-detail {
  color: #555;
  font-size: 0.95rem;
}

.booking-detail strong {
  color: #333;
}

.booking-actions {
  display: flex;
  justify-content: flex-end;
}

.btn-cancel {
  background: #dc3545;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-cancel:hover:not(:disabled) {
  background: #c82333;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(220, 53, 69, 0.3);
}

.btn-cancel:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.booking-review {
  margin-top: 20px;
}

.no-bookings {
  text-align: center;
  padding: 60px 20px;
  color: #666;
}

.btn-link {
  display: inline-block;
  margin-top: 20px;
  padding: 12px 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  text-decoration: none;
  border-radius: 8px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-link:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
}

@media (max-width: 768px) {
  .booking-header {
    flex-direction: column;
    gap: 16px;
  }
  
  .booking-details {
    grid-template-columns: 1fr;
  }
}
</style>

