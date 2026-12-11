import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import RecipeDetails from '@/views/RecipeDetails.vue'
import LoginView from '@/views/LoginView.vue'
import RegisterView from '@/views/RegisterView.vue'
import MenuView from '@/views/MenuView.vue'
import ListeView from '@/views/ListeView.vue'
import ProfileView from '@/views/ProfileView.vue'
import { useAuthStore } from '@/stores/auth'
//
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {path: '/', name: 'home', component: HomeView},
    {path: '/recipe/:id', name: 'recipe-details', component: RecipeDetails},
    {path: '/login', name: 'login', component: LoginView},
    {path: '/register', name: 'register', component: RegisterView},
    {path: '/menu', name: 'menu', component: MenuView, meta: { requiresAuth: true } },
    {path: '/liste', name: 'liste', component: ListeView, meta: { requiresAuth: true } },
    {path: '/profil', name: 'profil', component: ProfileView, meta: { requiresAuth: true } }
  ],
})

// Vérification de l'authentification avant chaque navigation
router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    next('/login') // Redirige vers la page de login si l'utilisateur n'est pas authentifié
  } else {
    next() // Continue la navigation
  }
})
export default router
