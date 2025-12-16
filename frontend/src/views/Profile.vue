<template>
  <div class="profile">
    <div class="card">
      <h2>{{ t('profilePage.title') }}</h2>
      
      <div class="field">
        <label>{{ t('profilePage.emailLabel') }}</label>
        <p class="value">{{ profile.email || '—' }}</p>
      </div>

      <div class="field">
        <label>{{ t('profilePage.name') }}</label>
        <p class="value">{{ profile.name || '—' }}</p>
      </div>

      <div class="field">
        <label>{{ t('profilePage.age') }}</label>
        <p class="value">{{ profile.age != null ? profile.age : '—' }}</p>
      </div>

      <div class="field">
        <label>{{ t('profilePage.gender') }}</label>
        <p class="value">{{ profile.gender || '—' }}</p>
      </div>

      <div class="field">
        <label>{{ t('profilePage.location') }}</label>
        <p class="value">{{ profile.location || '—' }}</p>
      </div>

      <div class="field" v-if="profile.avatar">
        <label>{{ t('profilePage.avatar') }}</label>
        <div class="avatar-preview">
          <img :src="getAvatarUrl(profile.avatar)" alt="Avatar" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getProfile } from '../services/api'
import { useI18n } from '../i18n'

const { t } = useI18n()

const profile = ref({
  email: '',
  name: '',
  age: null,
  gender: '',
  location: '',
  avatar: null
})

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

const getAvatarUrl = (avatarPath) => {
  if (!avatarPath) return ''
  if (avatarPath.startsWith('http')) return avatarPath
  return `${apiBase}${avatarPath}`
}

const loadProfile = async () => {
  try {
    const data = await getProfile()
    profile.value = {
      email: data.email || '',
      name: data.name || '',
      age: data.age ?? null,
      gender: data.gender || '',
      location: data.location || '',
      avatar: data.avatar || null
    }
  } catch (error) {
    console.error('Error loading profile:', error)
  }
}

onMounted(() => {
  loadProfile()
})
</script>

<style scoped>
.profile {
  width: 100%;
  max-width: 600px;
  margin: 0 auto;
}

.field {
  margin-bottom: 16px;
}

.value {
  margin: 4px 0 0 0;
  font-size: 0.95rem;
  color: #4b5563;
}

.avatar-preview {
  margin-top: 10px;
}

.avatar-preview img {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 50%;
  border: 2px solid #667eea;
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

