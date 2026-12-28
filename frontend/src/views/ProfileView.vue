<script setup>
import { ref } from 'vue'
import { logout } from '@/api/auth.js'
import {useAuthStore} from '@/stores/auth.js'
import { useRouter } from 'vue-router'

const router = useRouter() // pour changer de page après login

const email = ref('')
const password = ref('')
const name = ref('')
const auth = useAuthStore()

async function onLogout() {
  // Logique pour se déconnecter (par exemple, supprimer le token d'authentification)
  await logout()

  // Rediriger vers la page de login après la déconnexion
  router.push('/login')
}


</script>


<template>
  <div class="flex min-h-screen flex-col justify-center px-6 pb-16">
    <h2 class="font-display text-[32px] italic leading-[1.1]">Votre profil</h2>
    <div class="mt-8 space-y-4">
      <div>
        <label for="name" class="text-[13px] font-medium">Pseudonyme</label>
        <input
          type="text"
          id="name"
          v-model="name"
          value="auth.user.name"  
          placeholder="Votre nom"
          class="mt-1.5 h-11 w-full rounded border border-border bg-background px-3 text-[15px] outline-none focus:border-foreground"
        />
      </div>
      <div>
        <label for="email" class="text-[13px] font-medium">Email</label>
        <input
          type="email"
          id="email"
          v-model="email"
          placeholder={{auth.user.email}}
          class="mt-1.5 h-11 w-full rounded border border-border bg-background px-3 text-[15px] outline-none focus:border-foreground"
        />
        <p>{{ auth.user.email }}</p>
      </div>
      <div>
        <label for="password" class="text-[13px] font-medium">Mot de passe</label>
        <input
          type="password"
          id="password"
          v-model="password"
          required
          placeholder="••••••••"
          class="mt-1.5 h-11 w-full rounded border border-border bg-background px-3 text-[15px] outline-none focus:border-foreground"
        />
      </div>
      <button
        @click="onLogout"
        type="button"
        class="h-11 w-full rounded bg-primary text-[14px] font-medium text-primary-foreground"
      >
        Se déconnecter
      </button>
    </div>
    
    
  </div>
</template>
