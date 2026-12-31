<script setup>
import { ref, onMounted, computed } from "vue";
import {getMenu} from "@/api/menu.js";
import { useAuthStore } from "@/stores/auth.js";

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
  <div class="px-4 py-6">
    <h1 class="titre-page">Mon menu</h1>

    <p v-if="loading">Chargement...</p>
    <p v-else-if="error" class="py-10 text-center text-danger">Erreur : {{ error }}</p>
    <p v-else-if="menu.length === 0" class="py-10 text-center text-muted-foreground">
      Votre menu est vide
    </p>

    <section v-if="toBuy.length > 0" class="mt-6">
      <h2 class="titre-section">À acheter</h2>
      <article v-for="item in toBuy" :key="item.id" class="flex items-center justify-between border-b border-border py-3">
        <div>
          <h3 class="font-display text-[20px]">{{ item.recipe.name }}</h3>
          <p class="text-[12px] text-muted-foreground">{{ item.selected_servings }} couverts</p>
        </div>
        <button type="button" class="text-[13px] text-danger" @click="onRemove(item.id)">Retirer</button>
      </article>
    </section>

    <section v-if="bought.length > 0" class="mt-8">
      <h2 class="titre-section">Historique</h2>
      <article v-for="item in bought" :key="item.id" class="border-b border-border py-3">
        <h3 class="font-display text-[20px]">{{ item.recipe.name }}</h3>
      </article>
    </section>
  </div>
</template>