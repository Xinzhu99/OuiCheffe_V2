import './assets/main.css'
import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import { useAuthStore } from './stores/auth'

const app = createApp(App)

app.use(createPinia())
app.use(router)


const auth = useAuthStore()  //on ouvre le cahier 
auth.restoreSession().finally(() => { //on vérifie la carte de membre (cookie) avant de lancer l'app
  app.mount('#app')
})
