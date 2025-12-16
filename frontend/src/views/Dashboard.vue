<template>
  <div class="dashboard">
    <div class="card">
      <div class="header">
        <div>
          <h2>{{ t('dashboard.title') }}{{ profile && profile.name ? `, ${profile.name}` : '' }}!</h2>
          <p>{{ t('dashboard.subtitle') }}</p>
        </div>
        <div v-if="profile" class="user-chip">
          <span class="user-name">{{ profile.name || t('profilePage.title') }}</span>
          <span class="user-email">{{ profile.email }}</span>
        </div>
      </div>
      
      <div class="actions-row">
        <button @click="uploadPhoto" class="btn-primary">
          {{ t('dashboard.uploadPhoto') }}
        </button>
        <button @click="openCamera" class="btn-secondary">
          {{ t('dashboard.cameraPhoto') }}
        </button>
      </div>

      <div v-if="showCamera" class="camera-box">
        <video ref="videoRef" autoplay playsinline class="camera-video"></video>
        <div class="camera-actions">
          <button @click="takeSnapshot" class="btn-primary">{{ t('dashboard.cameraPhoto') }}</button>
          <button @click="closeCamera" class="btn-ghost">{{ t('common.cancel') }}</button>
        </div>
      </div>

      <div v-if="loading" class="loading">{{ t('common.loading') }}</div>
      
      <div v-if="recommendations.length > 0" class="recommendations">
        <h3>{{ t('dashboard.recommendationsTitle') }}</h3>
        <div class="haircut-grid">
          <div 
            v-for="haircut in recommendations" 
            :key="haircut.id" 
            class="haircut-card"
            @click="$router.push(`/haircuts/${haircut.id}`)"
          >
            <img 
              v-if="haircut.image" 
              :src="getImageUrl(haircut.image)" 
              :alt="haircut.name"
              class="haircut-image"
            />
            <div class="haircut-info">
              <h4>{{ haircut.name }}</h4>
              <p class="haircut-desc">{{ haircut.description }}</p>
            </div>
          </div>
        </div>
      </div>

      <div v-else-if="!loading && !recommendations.length" class="no-recommendations">
        <p>{{ t('dashboard.noRecommendations') }}</p>
      </div>
    </div>

    <input 
      ref="fileInput" 
      type="file" 
      accept="image/*" 
      @change="handleFileUpload" 
      style="display: none"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getRecommendations, uploadPhoto as uploadPhotoAPI, getProfile } from '../services/api'
import { useI18n } from '../i18n'
import { useRouter } from 'vue-router'

const router = useRouter()
const { t } = useI18n()
const recommendations = ref([])
const loading = ref(false)
const fileInput = ref(null)
const profile = ref(null)
const showCamera = ref(false)
const videoRef = ref(null)
let mediaStream = null

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const getImageUrl = (imagePath) => {
  if (!imagePath) return ''
  if (imagePath.startsWith('http')) return imagePath
  return `${apiBase}${imagePath}`
}

const uploadPhoto = () => {
  fileInput.value?.click()
}

const openCamera = async () => {
  try {
    showCamera.value = true
    mediaStream = await navigator.mediaDevices.getUserMedia({ video: true })
    if (videoRef.value) {
      videoRef.value.srcObject = mediaStream
    }
  } catch (e) {
    showCamera.value = false
    alert(t('dashboard.cameraError'))
  }
}

const closeCamera = () => {
  if (mediaStream) {
    mediaStream.getTracks().forEach(t => t.stop())
    mediaStream = null
  }
  showCamera.value = false
}

const takeSnapshot = async () => {
  if (!videoRef.value) return
  const video = videoRef.value
  const canvas = document.createElement('canvas')
  canvas.width = video.videoWidth || 640
  canvas.height = video.videoHeight || 480
  const ctx = canvas.getContext('2d')
  ctx.drawImage(video, 0, 0, canvas.width, canvas.height)

  canvas.toBlob(async (blob) => {
    if (!blob) return
    loading.value = true
    try {
      const file = new File([blob], 'camera.jpg', { type: 'image/jpeg' })
      const formData = new FormData()
      formData.append('image', file)
      await uploadPhotoAPI(formData)
      await loadRecommendations()
      alert(t('dashboard.cameraSuccess'))
    } catch (error) {
      alert(error?.response?.data?.detail || t('dashboard.uploadError'))
    } finally {
      loading.value = false
      closeCamera()
    }
  }, 'image/jpeg')
}

const handleFileUpload = async (event) => {
  const file = event.target.files[0]
  if (!file) return

  loading.value = true
  try {
    const formData = new FormData()
    formData.append('image', file)
    await uploadPhotoAPI(formData)
    await loadRecommendations()
    alert(t('dashboard.uploadSuccess'))
  } catch (error) {
    alert(error?.response?.data?.detail || t('dashboard.uploadError'))
  } finally {
    loading.value = false
    event.target.value = ''
  }
}

const loadRecommendations = async () => {
  try {
    const data = await getRecommendations()
    recommendations.value = data.recommendations || []
  } catch (error) {
    if (error?.response?.status !== 404) {
      console.error('Error loading recommendations:', error)
    }
  }
}

const loadProfile = async () => {
  try {
    profile.value = await getProfile()
  } catch (e) {
    // ignore
  }
}

onMounted(() => {
  loadRecommendations()
  loadProfile()
})
</script>

<style scoped>
.dashboard {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.user-chip {
  padding: 8px 12px;
  border-radius: 999px;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  display: flex;
  flex-direction: column;
}

.user-name {
  font-weight: 600;
  font-size: 0.95rem;
}

.user-email {
  font-size: 0.8rem;
  color: #6b7280;
}

.actions-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 12px;
}

.btn-primary {
  flex: 1;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 14px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 8px;
  cursor: pointer;
  margin: 20px 0;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.btn-secondary {
  flex: 1;
  background: white;
  color: #4b5563;
  border: 1px solid #e5e7eb;
  padding: 14px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 8px;
  cursor: pointer;
  margin: 20px 0;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  background: #f3f4f6;
}

.btn-ghost {
  background: transparent;
  border: 1px solid #e5e7eb;
  color: #6b7280;
  padding: 10px 14px;
  border-radius: 999px;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
}

.camera-box {
  margin-top: 10px;
  padding: 14px;
  border-radius: 16px;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.camera-video {
  width: 100%;
  border-radius: 12px;
  background: #000;
}

.camera-actions {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-top: 6px;
}

.recommendations {
  margin-top: 30px;
}

.recommendations h3 {
  margin-bottom: 20px;
  color: #333;
}

.haircut-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.haircut-card {
  background: #f8f9fa;
  border-radius: 12px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.haircut-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
  border-color: #667eea;
}

.haircut-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.haircut-info {
  padding: 16px;
}

.haircut-info h4 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 1.1rem;
}

.haircut-desc {
  margin: 0;
  color: #666;
  font-size: 0.9rem;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.loading {
  text-align: center;
  padding: 20px;
  color: #666;
}

.no-recommendations {
  text-align: center;
  padding: 40px;
  color: #666;
}

@media (max-width: 768px) {
  .haircut-grid {
    grid-template-columns: 1fr;
  }
}
</style>

