<script setup>
import { Minus, Plus, Users } from '@lucide/vue'

const servings = defineModel({ type: Number, required: true })
</script>

<template>
  <div class="inline-flex items-center gap-2 text-sm">
    <Users :size="16" :stroke-width="1.75" class="text-muted-foreground" />
    <div class="flex items-center overflow-hidden rounded border border-border bg-background">
      <button
        type="button"
        class="flex h-11 w-11 items-center justify-center transition-colors active:bg-muted disabled:opacity-30"
        :disabled="servings <= 1"
        aria-label="Retirer un couvert"
        @click="servings--"
      >
        <Minus :size="16" :stroke-width="2" />
      </button>
      <span class="w-[38px] text-center text-[17px] font-medium tabular-nums" aria-live="polite">{{ servings }}</span>
      <button
        type="button"
        class="flex h-11 w-11 items-center justify-center transition-colors active:bg-muted"
        aria-label="Ajouter un couvert"
        :disabled="servings>=20"
        @click="servings++"
      >
        <Plus :size="16" :stroke-width="2" />
      </button>
    </div>
  </div>
</template>
