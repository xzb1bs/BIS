<template>
  <div class="reviews-component">
    <h3>{{ t('reviews.title') }}</h3>
    
    <!-- Review Form -->
    <div class="review-form card">
      <h4>{{ t('reviews.leaveTitle') }}</h4>
      <form @submit.prevent="submitReview">
        <div class="rating-input">
          <label>{{ t('reviews.ratingLabel') }}:</label>
          <select v-model.number="reviewForm.rating" required>
            <option value="">{{ t('reviews.ratingPlaceholder') }}</option>
            <option :value="5">5</option>
            <option :value="4">4</option>
            <option :value="3">3</option>
            <option :value="2">2</option>
            <option :value="1">1</option>
          </select>
        </div>
        
        <label>{{ t('reviews.commentLabel') }}</label>
        <textarea 
          v-model.trim="reviewForm.comment" 
          rows="4" 
          :placeholder="t('reviews.commentPlaceholder')"
        ></textarea>
        
        <button type="submit" :disabled="submitting">
          {{ submitting ? t('reviews.submitting') : t('reviews.submit') }}
        </button>
      </form>
      <div v-if="reviewMessage" class="msg" :class="reviewMessageClass">
        {{ reviewMessage }}
      </div>
    </div>

    <!-- Reviews List -->
    <div class="reviews-list">
      <h4>{{ t('reviews.listTitle') }} ({{ reviews.length }})</h4>
      
      <div v-if="loadingReviews" class="loading">{{ t('reviews.loading') }}</div>
      
      <div v-else-if="reviews.length > 0">
        <div 
          v-for="review in reviews" 
          :key="review.id" 
          class="review-item"
        >
          <div class="review-header">
            <div class="review-user">
              <strong>{{ review.user_name || review.user_email }}</strong>
            </div>
            <div class="review-rating">
              <span class="stars">{{ '★'.repeat(review.rating) }}{{ '☆'.repeat(5 - review.rating) }}</span>
              <span class="rating-number">{{ review.rating }}/5</span>
            </div>
          </div>
          <p v-if="review.comment" class="review-comment">{{ review.comment }}</p>
          <div class="review-date">{{ formatDate(review.created_at) }}</div>
        </div>
      </div>
      
      <div v-else class="no-reviews">
        <p>{{ t('reviews.empty') }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { createReview, getHaircutReviews } from '../services/api'
import { useI18n } from '../i18n'

const props = defineProps({
  haircutId: {
    type: [Number, String],
    required: true
  }
})

const { t, locale } = useI18n()

const reviewForm = reactive({
  rating: null,
  comment: ''
})

const reviews = ref([])
const loadingReviews = ref(false)
const submitting = ref(false)
const reviewMessage = ref('')
const reviewMessageClass = ref('')

const loadReviews = async () => {
  loadingReviews.value = true
  try {
    const data = await getHaircutReviews(props.haircutId)
    reviews.value = Array.isArray(data) ? data : (data.results || [])
  } catch (error) {
    console.error('Error loading reviews:', error)
  } finally {
    loadingReviews.value = false
  }
}

const submitReview = async () => {
  reviewMessage.value = ''
  submitting.value = true
  
  try {
    await createReview({
      haircut: props.haircutId,
      rating: reviewForm.rating,
      comment: reviewForm.comment
    })
    
    reviewMessage.value = t('reviews.success')
    reviewMessageClass.value = 'success'
    
    // Reset form
    reviewForm.rating = null
    reviewForm.comment = ''
    
    // Reload reviews
    await loadReviews()
  } catch (error) {
    reviewMessage.value = error?.response?.data?.detail || t('reviews.error')
    reviewMessageClass.value = 'error'
  } finally {
    submitting.value = false
  }
}

const getLocaleCode = () => {
  if (locale.value === 'en') return 'en-US'
  if (locale.value === 'kk') return 'kk-KZ'
  return 'ru-RU'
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

onMounted(() => {
  loadReviews()
})
</script>

<style scoped>
.reviews-component {
  width: 100%;
}

.reviews-component h3 {
  margin-bottom: 24px;
  color: #333;
}

.review-form {
  margin-bottom: 40px;
  padding: 24px;
}

.review-form h4 {
  margin-bottom: 20px;
  color: #333;
}

.rating-input {
  margin-bottom: 16px;
}

.rating-input select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  font-size: 1rem;
  font-family: inherit;
}

.rating-input select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  font-size: 1rem;
  font-family: inherit;
  resize: vertical;
}

textarea:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.review-form button {
  width: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 14px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 8px;
  cursor: pointer;
  margin-top: 16px;
  transition: all 0.3s ease;
}

.review-form button:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.review-form button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.reviews-list h4 {
  margin-bottom: 20px;
  color: #333;
}

.review-item {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 12px;
  margin-bottom: 16px;
}

.review-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.review-user strong {
  color: #333;
}

.review-rating {
  display: flex;
  align-items: center;
  gap: 8px;
}

.stars {
  color: #ffc107;
  font-size: 1.2rem;
}

.rating-number {
  color: #666;
  font-size: 0.9rem;
}

.review-comment {
  color: #555;
  line-height: 1.6;
  margin: 12px 0;
}

.review-date {
  color: #999;
  font-size: 0.85rem;
}

.loading, .no-reviews {
  text-align: center;
  padding: 40px;
  color: #666;
}

.card {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}
</style>

