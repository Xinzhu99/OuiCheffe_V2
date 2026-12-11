<script setup>
import { RouterView } from 'vue-router'
import NavBar  from './components/NavBar.vue'

</script>

<template>
  <div class="mx-auto min-h-screen max-w-[680px] border-x border-border bg-background pb-16">
    <RouterView />
    <NavBar />
  </div>
</template>

<style scoped></style>