<template>
  <div class="haircut-detail">
    <div v-if="loading" class="loading">Загрузка...</div>
    
    <div v-else-if="haircut" class="card">
      <button @click="$router.back()" class="back-btn">← Назад</button>
      
      <div class="haircut-header">
        <img 
          v-if="haircut.image" 
          :src="getImageUrl(haircut.image)" 
          :alt="haircut.name"
          class="haircut-main-image"
        />
        <div class="haircut-header-info">
          <h2>{{ haircut.name }}</h2>
          <p class="haircut-description">{{ haircut.description }}</p>
          <div class="haircut-meta">
            <span class="tag">{{ haircut.hair_type }}</span>
            <span class="tag">{{ haircut.suitable_face_shapes }}</span>
          </div>
        </div>
      </div>

      <div class="actions">
        <button @click="tryAR" class="btn-secondary">Попробовать в AR</button>
        <button @click="bookHaircut" class="btn-primary">Забронировать стрижку</button>
      </div>

      <div class="reviews-section">
        <ReviewsComponent :haircut-id="haircut.id" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getHaircut } from '../services/api'
import ReviewsComponent from '../components/ReviewsComponent.vue'

const route = useRoute()
const router = useRouter()
const haircut = ref(null)
const loading = ref(true)

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const getImageUrl = (imagePath) => {
  if (!imagePath) return ''
  if (imagePath.startsWith('http')) return imagePath
  return `${apiBase}${imagePath}`
}

const loadHaircut = async () => {
  try {
    const data = await getHaircut(route.params.id)
    haircut.value = data
  } catch (error) {
    console.error('Error loading haircut:', error)
    alert('Ошибка загрузки стрижки')
  } finally {
    loading.value = false
  }
}

const tryAR = () => {
  alert('AR функция будет доступна в будущем')
}

const bookHaircut = () => {
  router.push(`/bookings/new?haircut=${haircut.value.id}`)
}

onMounted(() => {
  loadHaircut()
})
</script>

<style scoped>
.haircut-detail {
  width: 100%;
  max-width: 1000px;
  margin: 0 auto;
}

.back-btn {
  background: transparent;
  border: none;
  color: #667eea;
  font-size: 1rem;
  cursor: pointer;
  padding: 8px 0;
  margin-bottom: 20px;
}

.back-btn:hover {
  text-decoration: underline;
}

.haircut-header {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
  margin-bottom: 30px;
}

.haircut-main-image {
  width: 100%;
  height: 400px;
  object-fit: cover;
  border-radius: 12px;
}

.haircut-header-info h2 {
  margin: 0 0 16px 0;
  color: #333;
}

.haircut-description {
  color: #666;
  line-height: 1.6;
  margin-bottom: 20px;
}

.haircut-meta {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.tag {
  background: #667eea;
  color: white;
  padding: 6px 14px;
  border-radius: 16px;
  font-size: 0.9rem;
}

.actions {
  display: flex;
  gap: 16px;
  margin-bottom: 40px;
}

.btn-primary, .btn-secondary {
  flex: 1;
  padding: 14px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 8px;
  cursor: pointer;
  border: none;
  transition: all 0.3s ease;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.btn-secondary {
  background: white;
  color: #667eea;
  border: 2px solid #667eea;
}

.btn-secondary:hover {
  background: #f8f9fa;
}

.reviews-section {
  margin-top: 40px;
  padding-top: 40px;
  border-top: 2px solid #e0e0e0;
}

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
}

@media (max-width: 768px) {
  .haircut-header {
    grid-template-columns: 1fr;
  }
  
  .haircut-main-image {
    height: 300px;
  }
  
  .actions {
    flex-direction: column;
  }
}
</style>

