<template>
  <div class="barbers">
    <div class="card-header">
      <div>
        <p class="eyebrow">{{ t('barbersPage.eyebrow') }}</p>
        <h2>{{ t('barbersPage.title') }}</h2>
        <p class="lead">{{ t('barbersPage.lead') }}</p>
      </div>
      <router-link to="/bookings/new" class="btn primary">{{ t('barbersPage.book') }}</router-link>
    </div>

    <div class="barber-grid">
      <div v-for="barber in barbers" :key="barber.id" class="barber-card">
        <div class="avatar" :style="{ backgroundImage: `url(${barber.photo})` }"></div>
        <div class="barber-info">
          <h3>{{ barber.name }}</h3>
          <p class="role">{{ barber.speciality }}</p>
          <p class="desc">{{ barber.bio }}</p>
          <div class="tags">
            <span v-for="tag in barber.tags" :key="tag" class="tag">{{ tag }}</span>
          </div>
        </div>
        <div class="actions">
          <router-link :to="`/bookings/new?barber=${barber.name}`" class="btn ghost">Записаться</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useI18n } from '../i18n'

const { t } = useI18n()

const barbers = [
  {
    id: 1,
    name: 'Артем Смирнов',
    speciality: 'Fade / Classic / Борода',
    bio: '12 лет опыта. Точная геометрия, чистые фейды, королевское бритьё.',
    photo: 'https://avatars.mds.yandex.net/i?id=0d59fa20c910e0ce9aebd4aef782bb06a3e167eb-9214225-images-thumbs&n=13',
    tags: ['Fade', 'Classic', 'Beard']
  },
  {
    id: 2,
    name: 'Даниил Кузнецов',
    speciality: 'Креатив / Цвет / Текстура',
    bio: 'Работаю с текстурой и цветом, делаю смелые и индивидуальные образы.',
    photo: 'https://avatars.mds.yandex.net/i?id=a58fbde21ef3eb9cc1a13e4c28ba72e497f1d14a-4120434-images-thumbs&n=13',
    tags: ['Color', 'Texture', 'Creative']
  },
  {
    id: 3,
    name: 'Марина Лебедева',
    speciality: 'Женские стрижки / Укладки',
    bio: 'Мягкие линии, легкие укладки и забота о здоровье волос.',
    photo: 'https://avatars.mds.yandex.net/i?id=19b35239e4d7b9f83ddfd4249bac0be13faedf1e-2769679-images-thumbs&n=13',
    tags: ['Women', 'Layers', 'Styling']
  },
  {
    id: 4,
    name: 'Илья Петров',
    speciality: 'Барбер / Контур / Бритва',
    bio: 'Четкий контур, чистое бритьё и идеальная симметрия.',
    photo: 'https://avatars.mds.yandex.net/i?id=e8d273f61ab5f7b0035fe43cffa055037a9cc3c4-4860111-images-thumbs&n=13',
    tags: ['Beard', 'Razor', 'Contour']
  }
]
</script>

<style scoped>
.barbers {
  background: #fff;
  padding: 28px;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(15, 23, 42, 0.08);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 18px;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 0.85rem;
  color: #4f46e5;
  font-weight: 700;
  margin-bottom: 6px;
}

h2 {
  margin: 0 0 6px 0;
}

.lead {
  margin: 0;
  color: #475569;
}

.barber-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 16px;
}

.barber-card {
  border: 1px solid #e2e8f0;
  border-radius: 18px;
  padding: 16px;
  display: grid;
  grid-template-rows: auto 1fr auto;
  gap: 12px;
  background: #f8fafc;
}

.avatar {
  width: 100%;
  height: 180px;
  border-radius: 14px;
  background-size: cover;
  background-position: center;
}

.barber-info h3 {
  margin: 0;
}

.role {
  color: #6366f1;
  margin: 4px 0 8px 0;
  font-weight: 600;
}

.desc {
  color: #475569;
  margin: 0 0 10px 0;
  line-height: 1.5;
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.tag {
  background: #e0e7ff;
  color: #312e81;
  padding: 6px 10px;
  border-radius: 12px;
  font-size: 0.9rem;
  font-weight: 600;
}

.actions {
  display: flex;
  justify-content: flex-end;
}

.btn {
  padding: 10px 16px;
  border-radius: 12px;
  text-decoration: none;
  font-weight: 700;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn.primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  box-shadow: 0 12px 30px rgba(102, 126, 234, 0.25);
}

.btn.ghost {
  background: #fff;
  border: 1px solid #e2e8f0;
  color: #1f2937;
}

.btn:hover {
  transform: translateY(-2px);
}

@media (max-width: 640px) {
  .actions {
    justify-content: stretch;
  }
  .btn {
    width: 100%;
    text-align: center;
  }
}
</style>

