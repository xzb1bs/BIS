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

    <div class="barber-grid" v-if="barbers.length">
      <div v-for="barber in barbers" :key="barber.master_id" class="barber-card">
        <div class="avatar initials">
          <span>{{ getInitials(barber.name) }}</span>
        </div>
        <div class="barber-info">
          <h3>{{ barber.name }}</h3>
          <p class="role">{{ barber.specialization }}</p>
          <p v-if="barber.salon" class="desc">
            {{ barber.salon.name }}<span v-if="barber.salon.address"> • {{ barber.salon.address }}</span>
          </p>
        </div>
        <div class="actions">
          <router-link :to="`/bookings/new?barber=${barber.name}`" class="btn ghost">Записаться</router-link>
        </div>
      </div>
    </div>
    <div v-else class="loading">
      Нет барберов в базе. Добавьте записи в таблицу HairMaster.
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useI18n } from '../i18n'
import { getBarbers } from '../services/api'

const { t } = useI18n()
const barbers = ref([])

const loadBarbers = async () => {
  try {
    const data = await getBarbers()
    barbers.value = Array.isArray(data) ? data : (data.results || [])
  } catch (e) {
    console.error('Error loading barbers', e)
  }
}

const getInitials = (name) => {
  if (!name) return '?'
  const parts = name.split(' ')
  if (parts.length === 1) return parts[0][0]?.toUpperCase() || '?'
  return (parts[0][0] + parts[1][0]).toUpperCase()
}

onMounted(loadBarbers)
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
  background: #e5e7eb;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 1.4rem;
  color: #374151;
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

