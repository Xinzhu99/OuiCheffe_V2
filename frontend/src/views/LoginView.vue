<script setup>
import { ref } from 'vue'
import { useAuthStore } from '../stores/auth.js'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter() // pour changer de page après login
const email = ref('')
const password = ref('')
const error = ref(null)


async function onLogin() {
  error.value = null
  try {
    await auth.login(email.value, password.value)
    router.push('/') // redirige vers la page d'accueil après login
  } catch (e) {
    error.value = "Email ou mot de passe incorrect"
  }
}
</script>


<template>
  <div class="flex min-h-screen flex-col justify-center px-6 pb-16">
    <h2 class="font-display text-[32px] italic leading-[1.1]">Connectez-vous</h2>
    <form @submit.prevent="onLogin" class="mt-8 space-y-4">
      <div>
        <label for="email" class="text-[13px] font-medium">Email</label>
        <input
          type="email"
          id="email"
          v-model="email"
          required
          placeholder="vous@exemple.com"
          class="mt-1.5 h-11 w-full rounded border border-border bg-background px-3 text-[15px] outline-none focus:border-foreground"
        />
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
        type="submit"
        class="h-11 w-full rounded bg-primary text-[14px] font-medium text-primary-foreground"
      >
        Se connecter
      </button>
    </form>
    <p
      v-if="error"
      class="mt-4 rounded border border-[#C1633E] bg-[#FBEDE7] px-3 py-2 text-[13px] text-[#A6472A]"
    >
      {{ error }}
    </p>
    <p class="mt-6 text-center text-[13px] text-muted-foreground">
      Pas encore de compte ?
      <router-link to="/auth/register" class="text-foreground underline">Créer un compte</router-link>
    </p>
  </div>
</template>
