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
    <h2 class="font-display text-[32px] italic leading-[1.1]">Inscrivez-vous</h2>
    <form @submit.prevent="onRegister" class="mt-8 space-y-4">
      <div>
        <label for="name" class="text-[13px] font-medium">Nom</label>
        <input
          type="text"
          id="name"
          v-model="name"
          required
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
          required
          placeholder="Votre email"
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
      Vous avez déjà un compte ?
      <router-link to="/login" class="text-foreground underline">Créer un compte</router-link>
    </p>
  </div>
</template>
