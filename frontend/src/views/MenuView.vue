<script setup>
import { ref, onMounted, computed } from "vue";
import {getMenu} from "@/api/menu.js";
import { useAuthStore } from "@/stores/auth.js";
import { X } from '@lucide/vue'
import MenuCard from '@/components/MenuCard.vue'

const auth = useAuthStore();

const menu = ref([]); 
const loading = ref(true); 
const error = ref(null); 

//computed properties to filter the menu items based on their status
const toBuy = computed(() => menu.value.filter((item) => item.status === 'to_buy'))
const bought = computed(() => menu.value.filter((item) => item.status === 'bought'))

//function to fetch the menu from the backend
const fetchMenu = async () => {
  loading.value = true;
  error.value = null;

  try {
    menu.value = await getMenu(auth.accessToken)
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchMenu();
});
</script>

<template>
  <div class="px-6 py-8">
    <h1 class="titre-page">Mon menu</h1>

    <p v-if="loading">Chargement...</p>
    <p v-else-if="error" class="py-10 text-center text-danger">Erreur : {{ error }}</p>
    <p v-else-if="menu.length === 0" class="py-10 text-center text-muted-foreground">
      Votre menu est vide
    </p>

    <section v-if="toBuy.length > 0" class="mt-6">
      <h2 class="titre-section">À acheter</h2>
      <MenuCard v-for="item in toBuy" :key="item.id" :item="item">
        <button
          type="button"
          class="inline-flex h-10 shrink-0 items-center gap-1.5 rounded border border-foreground/70 px-3.5 text-[14px] font-medium"
          @click="onRemove(item.id)"
        >
          <X :size="16" :stroke-width="1.75" />
          Retirer
        </button>
      </MenuCard>
    </section>

    <section v-if="bought.length > 0" class="mt-8">
      <h2 class="titre-section">Historique</h2>
      <MenuCard v-for="item in bought" :key="item.id" :item="item" />
    </section>
  </div>
</template>
  
