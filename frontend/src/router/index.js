import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import RecipeDetails from '@/views/RecipeDetails.vue'
import LoginView from '@/views/LoginView.vue'
//
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path: '/', name: 'home', component: HomeView},
    {path: '/recipe/:id', name: 'recipe-details', component: RecipeDetails},
    {path: '/auth/login', name: 'login', component: LoginView}
  ],
})

export default router
