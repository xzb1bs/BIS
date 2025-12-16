import axios from 'axios'

const apiBase = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

export const api = axios.create({
  baseURL: apiBase,
  headers: { 'Content-Type': 'application/json' },
  timeout: 10000
})

// Token management
const getToken = () => {
  return localStorage.getItem('auth_token')
}

const setToken = (token) => {
  if (token) {
    localStorage.setItem('auth_token', token)
    api.defaults.headers.common['Authorization'] = `Token ${token}`
  }
}

const removeToken = () => {
  localStorage.removeItem('auth_token')
  delete api.defaults.headers.common['Authorization']
}

// Set token on initialization
const token = getToken()
if (token) {
  api.defaults.headers.common['Authorization'] = `Token ${token}`
}

api.interceptors.request.use(
  (config) => {
    const token = getToken()
    if (token) {
      config.headers.Authorization = `Token ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error?.response?.status === 401) {
      removeToken()
      window.location.href = '/login'
    }
    if (error?.response?.data?.detail) {
      return Promise.reject(error)
    }
    if (error.code === 'ECONNABORTED') {
      error.response = { data: { detail: 'Таймаут запроса к серверу' } }
    } else if (!error.response) {
      error.response = { data: { detail: 'Сервер недоступен' } }
    }
    return Promise.reject(error)
  }
)

// Auth functions
export async function registerUser(payload) {
  const { data } = await api.post('/register', payload)
  return data
}

export async function loginUser(payload) {
  const { data } = await api.post('/login', payload)
  if (data.token) {
    setToken(data.token)
  }
  return data
}

export function logout() {
  removeToken()
}

// Profile API
export async function getProfile() {
  const { data } = await api.get('/api/profile/')
  return data
}

export async function updateProfile(payload) {
  const { data } = await api.put('/api/profile/', payload)
  return data
}

// Haircuts API
export async function getHaircuts() {
  const { data } = await api.get('/api/haircuts/')
  return data
}

export async function getHaircut(id) {
  const { data } = await api.get(`/api/haircuts/${id}/`)
  return data
}

// Analysis API
export async function uploadPhoto(formData) {
  const { data } = await api.post('/api/analysis/upload/', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return data
}

export async function getAnalysisResult() {
  const { data } = await api.get('/api/analysis/result/')
  return data
}

// Recommendations API
export async function getRecommendations() {
  const { data } = await api.get('/api/recommendations/')
  return data
}

// Bookings API
export async function createBooking(payload) {
  const { data } = await api.post('/api/bookings/', payload)
  return data
}

export async function getMyBookings() {
  const { data } = await api.get('/api/bookings/my/')
  return data
}

export async function deleteBooking(id) {
  const { data } = await api.delete(`/api/bookings/${id}/`)
  return data
}

// Reviews API
export async function createReview(payload) {
  const { data } = await api.post('/api/reviews/', payload)
  return data
}

export async function getHaircutReviews(haircutId) {
  const { data } = await api.get(`/api/reviews/haircut/${haircutId}/`)
  return data
}

export { setToken, getToken, removeToken }





