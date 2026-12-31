<script setup>
import { RouterLink } from 'vue-router'
import { UtensilsCrossed } from '@lucide/vue'

defineProps({
  item: { type: Object, required: true },
})
</script>

<template>
  <article class="flex items-center gap-4 border-b border-border py-4 last:border-b-0">
    <RouterLink :to="`/recipe/${item.recipe.id}`" class="flex min-w-0 flex-1 items-center gap-4">
      <div class="flex h-16 w-16 shrink-0 items-center justify-center overflow-hidden rounded bg-muted text-muted-foreground">
        <img
          v-if="item.recipe.image_url"
          :src="item.recipe.image_url"
          :alt="item.recipe.name"
          class="h-full w-full object-cover"
        />
        <UtensilsCrossed v-else :size="24" :stroke-width="1.5" />
      </div>
      <div class="min-w-0">
        <h3 class="truncate text-[16px]">{{ item.recipe.name }}</h3>
        <p class="text-[14px] text-muted-foreground">
          {{ item.recipe.prep_time }} min · {{ item.selected_servings }} couverts
        </p>
      </div>
    </RouterLink>

    <slot />
  </article>
</template>