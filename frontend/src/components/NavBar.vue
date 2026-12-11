<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <nav
    class="fixed inset-x-0 bottom-0 z-20 border-t border-border bg-background"
    aria-label="Navigation principale"
  >
    <div class="mx-auto flex max-w-[680px] justify-around px-2">
      <RouterLink to="/" class="lien">Recettes</RouterLink>
      <RouterLink to="/liste" class="lien">Ma Liste</RouterLink>
      <RouterLink to="/menu" class="lien">Mon Menu</RouterLink>
      <RouterLink to="/profil" class="lien">Mon Profil</RouterLink>
    </div>
  </nav>
</template>

<style scoped>
.lien {
  flex: 1;
  padding: 12px 0;
  text-align: center;
  font-size: 11px;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  border-bottom: 2px solid transparent;
}

/* classe ajoutée automatiquement par RouterLink quand l'URL correspond exactement */
.router-link-exact-active {
  border-bottom-color: #010101;
}
</style>
