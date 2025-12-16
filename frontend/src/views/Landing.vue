<template>
  <div class="landing">
    <section class="hero">
      <div class="hero-content">
        <p class="eyebrow">Haircut that you wish</p>
        <h1>{{ t('hero.title') }}</h1>
        <p class="subtitle">{{ t('hero.subtitle') }}</p>
        <div class="hero-actions">
          <router-link to="/haircuts" class="btn primary">{{ t('hero.ctaPrimary') }}</router-link>
          <router-link to="/barbers" class="btn ghost">{{ t('hero.ctaSecondary') }}</router-link>
        </div>
        <div class="metrics">
          <div class="metric">
            <span class="metric-value">200+</span>
            <span class="metric-label">стрижек в каталоге</span>
          </div>
          <div class="metric">
            <span class="metric-value">50+</span>
            <span class="metric-label">барберов и салонов</span>
          </div>
          <div class="metric">
            <span class="metric-value">4.9★</span>
            <span class="metric-label">средний рейтинг</span>
          </div>
        </div>
      </div>
      <div class="hero-visual">
        <div class="glass">
          <img src="https://avatars.mds.yandex.net/i?id=62e4bf02e3ccbdd72fa9a179e9a4974298923f5a-6873210-images-thumbs&n=13" alt="Стрижка" />
          <div class="badge badge-primary">AI + AR</div>
          <div class="badge badge-secondary">Booking</div>
        </div>
        <div class="floating-card">
          <p class="floating-title">{{ t('highlights.ai') }}</p>
          <p class="floating-desc">{{ t('highlights.catalog') }}</p>
        </div>
      </div>
    </section>

    <section class="highlights">
      <h2>{{ t('steps.title') }}</h2>
      <div class="highlight-grid">
        <div class="highlight-card">
          <div class="icon">📸</div>
          <h3>{{ t('steps.upload') }}</h3>
        </div>
        <div class="highlight-card">
          <div class="icon">✨</div>
          <h3>{{ t('steps.choose') }}</h3>
        </div>
        <div class="highlight-card">
          <div class="icon">🕶️</div>
          <h3>{{ t('steps.try') }}</h3>
        </div>
      </div>
    </section>

    <section class="gallery">
      <div class="gallery-header">
        <div>
          <h2>{{ t('gallery.title') }}</h2>
          <p>{{ t('gallery.caption') }}</p>
        </div>
        <router-link to="/haircuts" class="btn ghost">{{ t('hero.ctaPrimary') }}</router-link>
      </div>
      <div class="gallery-grid">
        <img src="https://avatars.mds.yandex.net/i?id=243ca95c733d190e0f986d4434718ad58fbccd1a-9198030-images-thumbs&n=13" alt="haircut 1" />
        <img src="https://avatars.mds.yandex.net/i?id=57a44ed6b6143fd6cf243f297458b23078ad96b3-4012376-images-thumbs&n=13" alt="haircut 2" />
        <img src="https://menshaircuts.com/wp-content/uploads/2024/06/best-haircuts-for-men-tapered-curly-quiff-683x1024.jpg" alt="haircut 3" />
        <img src="https://menshaircuts.com/wp-content/uploads/2024/03/best-haircuts-for-men-gentlemans-comb-over-fade-683x1024.jpg" alt="haircut 4" />
      </div>
    </section>
  </div>
</template>

<script setup>
import { useI18n } from '../i18n'

const { t } = useI18n()
</script>

<style scoped>
.landing {
  color: #0f172a;
  display: flex;
  flex-direction: column;
  gap: 64px;
  padding-bottom: 32px;
}

.hero {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 32px;
  align-items: center;
  background: linear-gradient(145deg, rgba(102, 126, 234, 0.12), rgba(118, 75, 162, 0.12));
  border-radius: 28px;
  padding: 36px;
  position: relative;
  overflow: hidden;
}

.hero::after {
  content: '';
  position: absolute;
  inset: 0;
  background: radial-gradient(circle at 20% 20%, rgba(255,255,255,0.3), transparent 40%),
              radial-gradient(circle at 80% 10%, rgba(255,255,255,0.25), transparent 35%);
  pointer-events: none;
}

.hero-content {
  position: relative;
  z-index: 1;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 0.85rem;
  color: #4f46e5;
  font-weight: 700;
  margin-bottom: 10px;
}

h1 {
  font-size: clamp(32px, 4vw, 46px);
  line-height: 1.1;
  margin-bottom: 16px;
}

.subtitle {
  color: #475569;
  font-size: 1.05rem;
  line-height: 1.6;
  margin-bottom: 20px;
}

.hero-actions {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 24px;
}

.btn {
  padding: 12px 20px;
  border-radius: 12px;
  font-weight: 700;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}

.btn.primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  box-shadow: 0 12px 30px rgba(102, 126, 234, 0.25);
}

.btn.primary:hover {
  transform: translateY(-2px);
}

.btn.ghost {
  background: rgba(255,255,255,0.9);
  border: 1px solid #e2e8f0;
  color: #1f2937;
}

.metrics {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 12px;
}

.metric {
  background: #fff;
  border-radius: 14px;
  padding: 14px;
  box-shadow: 0 12px 35px rgba(15, 23, 42, 0.08);
}

.metric-value {
  display: block;
  font-size: 1.3rem;
  font-weight: 800;
  color: #1f2937;
}

.metric-label {
  color: #475569;
  font-size: 0.95rem;
}

.hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
}

.glass {
  width: min(420px, 100%);
  background: rgba(255,255,255,0.72);
  border-radius: 24px;
  padding: 14px;
  box-shadow: 0 20px 60px rgba(15, 23, 42, 0.15);
  backdrop-filter: blur(8px);
  position: relative;
}

.glass img {
  width: 100%;
  border-radius: 18px;
  height: 320px;
  object-fit: cover;
}

.badge {
  position: absolute;
  padding: 10px 14px;
  border-radius: 14px;
  color: #fff;
  font-weight: 700;
  font-size: 0.9rem;
  box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}

.badge-primary {
  top: 16px;
  right: 16px;
  background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
}

.badge-secondary {
  bottom: 16px;
  left: 16px;
  background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
}

.floating-card {
  position: absolute;
  bottom: -12px;
  right: -8px;
  background: #0f172a;
  color: white;
  padding: 14px 16px;
  border-radius: 14px;
  box-shadow: 0 16px 40px rgba(15, 23, 42, 0.3);
  max-width: 220px;
}

.floating-title {
  margin: 0;
  font-weight: 700;
}

.floating-desc {
  margin: 6px 0 0 0;
  color: rgba(255,255,255,0.8);
  font-size: 0.95rem;
}

.highlights h2,
.gallery h2 {
  margin-bottom: 12px;
  font-size: 28px;
}

.highlights {
  background: #fff;
  padding: 32px;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(15, 23, 42, 0.08);
}

.highlight-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
}

.highlight-card {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  padding: 18px;
  border-radius: 16px;
  display: grid;
  gap: 10px;
}

.highlight-card .icon {
  font-size: 28px;
}

.gallery {
  background: #fff;
  padding: 32px;
  border-radius: 22px;
  box-shadow: 0 20px 60px rgba(15, 23, 42, 0.08);
}

.gallery-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  margin-bottom: 20px;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 12px;
}

.gallery-grid img {
  width: 100%;
  height: 220px;
  object-fit: cover;
  border-radius: 16px;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.gallery-grid img:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(0,0,0,0.18);
}

@media (max-width: 768px) {
  .hero {
    padding: 24px;
  }

  .gallery-grid img {
    height: 180px;
  }
}
</style>

