<template>
  <div class="haircut-list">
    <div class="card">
      <div class="header-row">
        <div>
          <p class="eyebrow">{{ t('haircutsPage.eyebrow') }}</p>
          <h2>{{ t('haircutsPage.title') }}</h2>
          <p class="lead">{{ t('haircutsPage.lead') }}</p>
        </div>
        <div class="search-box">
          <input
            v-model.trim="search"
            type="text"
            :placeholder="t('haircutsPage.searchPlaceholder')"
            @keyup.enter="onSearch"
          />
          <button type="button" @click="onSearch">
            {{ t('haircutsPage.searchButton') }}
          </button>
        </div>
      </div>
      
      <div v-if="loading" class="loading">{{ t('common.loading') }}</div>
      
      <div v-else-if="displayHaircuts.length > 0" class="haircut-grid">
        <div 
          v-for="haircut in displayHaircuts" 
          :key="haircut.id" 
          class="haircut-card"
          @click="haircut.id ? $router.push(`/haircuts/${haircut.id}`) : null"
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
            <div class="haircut-tags">
              <span class="tag">{{ haircut.hair_type }}</span>
            </div>
          </div>
        </div>
      </div>
      
      <div v-else class="no-haircuts">
        <p>{{ t('haircutsPage.empty') }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useI18n } from '../i18n'
import { getHaircuts } from '../services/api'

const haircuts = ref([])
const loading = ref(true)
const search = ref('')
const { t } = useI18n()

const fallbackHaircuts = [
  {
    id: 1,
    name: 'Mid Fade + Textured Crop',
    description: 'Чистый средний фейд и текстурированный топ для повседневного стиля.',
    hair_type: 'Straight / Wavy',
    image: 'https://avatars.mds.yandex.net/i?id=243ca95c733d190e0f986d4434718ad58fbccd1a-9198030-images-thumbs&n=13'
  },
  {
    id: 2,
    name: 'Classic Pompadour',
    description: 'Классический объемный помпадур с гладкой укладкой.',
    hair_type: 'Straight',
    image: 'https://avatars.mds.yandex.net/i?id=57a44ed6b6143fd6cf243f297458b23078ad96b3-4012376-images-thumbs&n=13',
  },
  {
    id: 3,
    name: 'Tapered Curly Quiff',
    description: 'В тех случаях, когда вам нужно выглядеть безупречно и утонченно, вы можете сделать короткую прическу.',
    hair_type: 'Curly',
    image: 'https://menshaircuts.com/wp-content/uploads/2024/06/best-haircuts-for-men-tapered-curly-quiff-683x1024.jpg',
  },
  {
    id: 4,
    name: 'Gentleman’s Haircut',
    description: 'Аккуратная джентельменская стрижка для мужчин.',
    hair_type: 'Straight / Wavy',
    image: 'https://menshaircuts.com/wp-content/uploads/2024/03/best-haircuts-for-men-gentlemans-comb-over-fade-683x1024.jpg'
  }
]

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const getImageUrl = (imagePath) => {
  if (!imagePath) return ''
  if (imagePath.startsWith('http')) return imagePath
  return `${apiBase}${imagePath}`
}

const displayHaircuts = computed(() => {
  if (haircuts.value && haircuts.value.length > 0) {
    return haircuts.value
  }
  return fallbackHaircuts
})

const loadHaircuts = async () => {
  try {
    const params = search.value ? { search: search.value } : undefined
    const data = await getHaircuts(params)
    haircuts.value = data.results || data
  } catch (error) {
    console.error('Error loading haircuts:', error)
    alert('Ошибка загрузки стрижек')
  } finally {
    loading.value = false
  }
}

const onSearch = () => {
  loading.value = true
  loadHaircuts()
}
onMounted(() => {
  loadHaircuts()
})
</script>

<style scoped>
.haircut-list {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
}

.header-row {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 10px;
}

.search-box {
  display: flex;
  gap: 8px;
  align-items: center;
}

.search-box input {
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  min-width: 200px;
}

.search-box button {
  padding: 8px 14px;
  border-radius: 8px;
  border: none;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  font-weight: 600;
  cursor: pointer;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 0.85rem;
  color: #4f46e5;
  font-weight: 700;
  margin-bottom: 6px;
}

.lead {
  margin: 6px 0 0 0;
  color: #475569;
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
  margin: 0 0 12px 0;
  color: #666;
  font-size: 0.9rem;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.haircut-tags {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.tag {
  background: #667eea;
  color: white;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 0.8rem;
}

.loading {
  text-align: center;
  padding: 40px;
  color: #666;
}

.no-haircuts {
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

