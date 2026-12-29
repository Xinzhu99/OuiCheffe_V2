<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Check, CircleUserRound, Pencil, X } from '@lucide/vue'
import { logout, changePassword, updateName } from '@/api/auth.js'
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

const editionNom = ref(false)
const nouveauNom = ref('')
const erreurNom = ref('')

function ouvrirEditionNom() {
  nouveauNom.value = auth.user?.name ?? ''
  erreurNom.value = ''
  editionNom.value = true
}

async function enregistrerNom() {
  if (!nouveauNom.value.trim()) return
  try {
    auth.user = await updateName(nouveauNom.value, auth.accessToken)
    editionNom.value = false
  } catch (error) {
    erreurNom.value = error.message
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
    <h1 class="titre-page">Votre profil</h1>

    <div class="mt-6 flex justify-center">
      <div class="flex h-24 w-24 items-center justify-center rounded-full bg-muted text-muted-foreground">
        <CircleUserRound :size="48" :stroke-width="1.25" />
      </div>
    </div>

    <div class="mt-8 space-y-6">
      <form
        v-if="editionNom"
        class="border-b border-border pb-4"
        @submit.prevent="enregistrerNom"
        @keydown.esc="editionNom = false"
      >
        <p class="surtitre">NOM</p>
        <div class="mt-1 flex items-center gap-2">
          <input v-model="nouveauNom" type="text" maxlength="100" class="champ h-10" autofocus />
          <button type="submit" class="flex h-10 w-10 shrink-0 items-center justify-center" aria-label="Enregistrer le nom" :disabled="!nouveauNom.trim()">
            <Check :size="18" :stroke-width="1.75" />
          </button>
          <button type="button" class="flex h-10 w-10 shrink-0 items-center justify-center text-muted-foreground" aria-label="Annuler" @click="editionNom = false">
            <X :size="18" :stroke-width="1.75" />
          </button>
        </div>
        <p v-if="erreurNom" class="mt-2 text-[13px] text-danger">{{ erreurNom }}</p>
      </form>

      <div v-else class="flex items-center justify-between border-b border-border pb-4">
        <div>
          <p class="surtitre">NOM</p>
          <p class="mt-1 text-[16px]">{{ auth.user?.name }}</p>
        </div>
        <button type="button" class="flex h-10 w-10 items-center justify-center text-muted-foreground" aria-label="Modifier le nom" @click="ouvrirEditionNom">
          <Pencil :size="18" :stroke-width="1.75" />
        </button>
      </div>

      <div class="border-b border-border pb-4">
        <p class="surtitre">Email</p>
        <p class="mt-1 text-[16px]">{{ auth.user?.email }}</p>
      </div>

      <div class="flex items-center justify-between border-b border-border pb-4">
        <div>
          <p class="surtitre">Mot de passe</p>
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
      class="overlay"
      @click.self="confirmationOuverte = false"
    >
      <div class="modale" role="dialog" aria-modal="true">
        <h2 class="titre-section">Se déconnecter ?</h2>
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
      class="overlay"
      @click.self="fermerPopup"
    >
      <div class="modale">
        <div class="flex items-center justify-between">
          <h2 class="titre-section">Changer votre mot de passe</h2>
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
            class="champ h-12 px-3.5"
            autofocus
          />
          <input
            v-model="nouveauMdp"
            type="password"
            placeholder="Nouveau mot de passe"
            class="champ h-12 px-3.5"
          />
          <p v-if="erreurMdp" class="mt-2 text-[13px] text-danger">{{ erreurMdp }}</p>
          <button
            type="submit"
            class="btn-primaire h-12 text-[15px]"
            :disabled="!mdpActuel || !nouveauMdp"
          >
            Confirmer
          </button>
        </form>
      </div>
    </div>
  </div>
</template>
