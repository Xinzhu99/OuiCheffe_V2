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
    <h2 class="titre-page text-[32px]">Connectez-vous</h2>
    <form @submit.prevent="onLogin" class="mt-8 space-y-4">
      <div>
        <label for="email" class="label">Email</label>
        <input
          type="email"
          id="email"
          v-model="email"
          required
          placeholder="vous@exemple.com"
          class="champ mt-1.5"
        />
      </div>
      <div>
        <label for="password" class="label">Mot de passe</label>
        <input
          type="password"
          id="password"
          v-model="password"
          required
          placeholder="••••••••"
          class="champ mt-1.5"
        />
      </div>
      <button
        type="submit"
        class="btn-primaire"
      >
        Se connecter
      </button>
    </form>
    <p
      v-if="error"
      class="alerte-erreur mt-4"
    >
      {{ error }}
    </p>
    <p class="mt-6 text-center text-[13px] text-muted-foreground">
      Pas encore de compte ?
      <router-link to="/register" class="text-foreground underline">Créer un compte</router-link>
    </p>
  </div>
</template>
