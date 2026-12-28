<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { CircleUserRound, Pencil, X } from '@lucide/vue'
import { logout, changePassword } from '@/api/auth.js'
import { useAuthStore } from '@/stores/auth.js'

const router = useRouter()
const auth = useAuthStore()

const popupOuvert = ref(false)
const mdpActuel = ref('')
const nouveauMdp = ref('')

const erreurMdp = ref('')
const successMdp = ref('')

function fermerPopup() {
  popupOuvert.value = false
  mdpActuel.value = ''
  nouveauMdp.value = ''
}

// TODO: brancher sur une route backend de changement de mot de passe (inexistante pour l'instant)
async function confirmerMdp() {
  erreurMdp.value = ''

  try {
    await changePassword(mdpActuel.value, nouveauMdp.value, auth.accessToken)
    successMdp.value = 'Mot de passe changé avec succès.'
    fermerPopup()
    successMdp.value = 'Mot de passe changé avec succès.'
  } catch (error) {
    erreurMdp.value = error.message
  }
}

const confirmationOuverte = ref(false)

async function seDeconnecter() {
  confirmationOuverte.value = false
  try {
    await logout()
  } finally {
    auth.$reset()
    router.push('/login')
  }
}
</script>

<template>
  <div class="px-6 pb-8 pt-8">
    <h1 class="font-display text-[34px] italic leading-[1.1]">Votre profil</h1>

    <div class="mt-6 flex justify-center">
      <div class="flex h-24 w-24 items-center justify-center rounded-full bg-muted text-muted-foreground">
        <CircleUserRound :size="48" :stroke-width="1.25" />
      </div>
    </div>

    <div class="mt-8 space-y-6">
      <div class="flex items-center justify-between border-b border-border pb-4">
        <div>
          <p class="text-[12px] font-medium uppercase tracking-[0.08em] text-muted-foreground">Pseudonyme</p>
          <p class="mt-1 text-[16px]">{{ auth.user?.name }}</p>
        </div>
        <button type="button" class="flex h-10 w-10 items-center justify-center text-muted-foreground" aria-label="Modifier le pseudonyme">
          <Pencil :size="18" :stroke-width="1.75" />
        </button>
      </div>

      <div class="border-b border-border pb-4">
        <p class="text-[12px] font-medium uppercase tracking-[0.08em] text-muted-foreground">Email</p>
        <p class="mt-1 text-[16px]">{{ auth.user?.email }}</p>
      </div>

      <div class="flex items-center justify-between border-b border-border pb-4">
        <div>
          <p class="text-[12px] font-medium uppercase tracking-[0.08em] text-muted-foreground">Mot de passe</p>
          <p class="mt-1 text-[16px]">••••••••</p>
        </div>
        <button
          type="button"
          class="flex h-10 w-10 items-center justify-center text-muted-foreground"
          aria-label="Changer le mot de passe"
          @click="popupOuvert = true"
        >
          <Pencil :size="18" :stroke-width="1.75" />
          
        </button>
        
      </div>
      <p v-if="successMdp" class="mt-2 text-[13px] text-[#10B981]">{{ successMdp }}</p>

    </div>

    <button
      type="button"
      class="mt-10 flex h-12 w-full items-center justify-center rounded border border-foreground/70 text-[15px] font-medium"
      @click="confirmationOuverte = true"
    >
      Se déconnecter
    </button>

    <div
      v-if="confirmationOuverte"
      class="fixed inset-0 z-30 flex items-center justify-center bg-black/40 px-6"
      @click.self="confirmationOuverte = false"
    >
      <div class="w-full max-w-sm rounded bg-background p-6" role="dialog" aria-modal="true">
        <h2 class="font-display text-[22px] font-semibold">Se déconnecter ?</h2>
        <p class="mt-2 text-[14px] text-muted-foreground">
          Vous devrez vous reconnecter pour retrouver votre liste et vos menus.
        </p>
        <div class="mt-6 flex gap-3">
          <button
            type="button"
            class="h-12 flex-1 rounded border border-foreground/70 text-[15px] font-medium"
            @click="confirmationOuverte = false"
          >
            Annuler
          </button>
          <button
            type="button"
            class="h-12 flex-1 rounded bg-primary text-[15px] font-medium text-primary-foreground"
            @click="seDeconnecter"
          >
            Se déconnecter
          </button>
        </div>
      </div>
    </div>

    <div
      v-if="popupOuvert"
      class="fixed inset-0 z-30 flex items-center justify-center bg-black/40 px-6"
      @click.self="fermerPopup"
    >
      <div class="w-full max-w-sm rounded bg-background p-6">
        <div class="flex items-center justify-between">
          <h2 class="font-display text-[22px] font-semibold">Changer votre mot de passe</h2>
          <button
            type="button"
            class="flex h-10 w-10 shrink-0 items-center justify-center text-foreground"
            aria-label="Fermer"
            @click="fermerPopup"
          >
            <X :size="20" :stroke-width="1.75" />
          </button>
        </div>

        <form class="mt-4 space-y-3" @submit.prevent="confirmerMdp">
          <input
            v-model="mdpActuel"
            type="password"
            placeholder="Mot de passe actuel"
            class="h-12 w-full rounded border border-border bg-background px-3.5 text-[15px] outline-none focus:border-foreground"
            autofocus
          />
          <input
            v-model="nouveauMdp"
            type="password"
            placeholder="Nouveau mot de passe"
            class="h-12 w-full rounded border border-border bg-background px-3.5 text-[15px] outline-none focus:border-foreground"
          />
          <p v-if="erreurMdp" class="mt-2 text-[13px] text-[#A6472A]">{{ erreurMdp }}</p>
          <button
            type="submit"
            class="h-12 w-full rounded bg-primary text-[15px] font-medium text-primary-foreground disabled:opacity-40"
            :disabled="!mdpActuel || !nouveauMdp"
          >
            Confirmer
          </button>
        </form>
      </div>
    </div>
  </div>
</template>
