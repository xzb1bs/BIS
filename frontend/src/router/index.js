import { createRouter, createWebHistory } from 'vue-router'
import { getToken } from '../services/api'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import Landing from '../views/Landing.vue'
import Dashboard from '../views/Dashboard.vue'
import Profile from '../views/Profile.vue'
import HaircutList from '../views/HaircutList.vue'
import HaircutDetail from '../views/HaircutDetail.vue'
import Booking from '../views/Booking.vue'
import MyBookings from '../views/MyBookings.vue'
import Barbers from '../views/Barbers.vue'

// Auth guard
const requireAuth = (to, from, next) => {
  const token = getToken()
  if (token) {
    next()
  } else {
    next('/login')
  }
}

// Guest guard (redirect if already logged in)
const requireGuest = (to, from, next) => {
  const token = getToken()
  if (token) {
    next('/dashboard')
  } else {
    next()
  }
}

const routes = [
  { 
    path: '/', 
    component: Landing
  },
  { 
    path: '/login', 
    component: Login,
    beforeEnter: requireGuest
  },
  { 
    path: '/register', 
    component: Register,
    beforeEnter: requireGuest
  },
  { 
    path: '/dashboard', 
    component: Dashboard,
    beforeEnter: requireAuth
  },
  { 
    path: '/barbers', 
    component: Barbers
  },
  { 
    path: '/profile', 
    component: Profile,
    beforeEnter: requireAuth
  },
  { 
    path: '/haircuts', 
    component: HaircutList,
    beforeEnter: requireAuth
  },
  { 
    path: '/haircuts/:id', 
    component: HaircutDetail,
    beforeEnter: requireAuth
  },
  { 
    path: '/bookings/new', 
    component: Booking,
    beforeEnter: requireAuth
  },
  { 
    path: '/bookings/my', 
    component: MyBookings,
    beforeEnter: requireAuth
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router










