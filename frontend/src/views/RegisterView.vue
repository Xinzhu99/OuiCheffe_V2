<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { register } from '@/api/auth.js'

const router = useRouter() // pour changer de page après login
const email = ref('')
const password = ref('')
const name = ref('')
const error = ref(null)


async function onRegister() {
  error.value = null
  try {
    await register(email.value, password.value, name.value)
    router.push('/login') // redirige vers la page de login après inscription
  } catch (e) {
    error.value = "Email ou mot de passe incorrect"
  }
}
</script>


<template>
  <div class="flex min-h-screen flex-col justify-center px-6 pb-16">
    <h2 class="titre-page text-[32px]">Inscrivez-vous</h2>
    <form @submit.prevent="onRegister" class="mt-8 space-y-4">
      <div>
        <label for="name" class="label">Nom</label>
        <input
          type="text"
          id="name"
          v-model="name"
          required
          placeholder="Votre nom"
          class="champ mt-1.5"
        />
      </div>
      <div>
        <label for="email" class="label">Email</label>
        <input
          type="email"
          id="email"
          v-model="email"
          required
          placeholder="Votre email"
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
      Vous avez déjà un compte ?
      <router-link to="/login" class="text-foreground underline">Créer un compte</router-link>
    </p>
  </div>
</template>
