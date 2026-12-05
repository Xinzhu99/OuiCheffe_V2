//pinia store pour partager les infos de l'user connecté
import { defineStore } from 'pinia'
import { login as apiLogin, getCurrentUser } from '@/api/auth'

export const useAuthStore = defineStore('auth', {
  // STATE = ce que le cahier contient
  state: () => ({
    accessToken: null,   // le ticket de table (en mémoire seulement)
    user: null,          // { id, name, brigade_id, ... }
  }),

  // GETTERS = des questions qu'on pose au cahier
  getters: {
    isLoggedIn: (state) => state.user !== null,   // connecté = on connaît l'user
  },

  // ACTIONS = ce qu'on fait avec le cahier
  actions: {
    async login(email, password) {
      const data = await apiLogin(email, password)  // 1. on récupère le ticket
      this.accessToken = data.access_token          // 2. on le note dans le cahier
      await this.fetchUser()                        // 3. on demande qui on est
    },

    async fetchUser() {
      this.user = await getCurrentUser(this.accessToken)  // on montre le ticket → on reçoit l'user
    },

    async restoreSession() {
        try {
            const data = await refresh()           // 1. on montre la carte de membre
            this.accessToken = data.access_token   // 2. on note le nouveau ticket
            await this.fetchUser()                 // 3. on redemande qui on est
        } catch {
            this.user = null                       // pas de cookie valide → pas connecté
        }
    },
  },
})