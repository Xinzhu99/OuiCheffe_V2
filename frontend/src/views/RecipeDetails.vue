

<script setup>
import { getRecipe } from '../api/recipe_details.js'
import { ref, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { Check, ChevronLeft, Plus, UtensilsCrossed } from '@lucide/vue'
import ServingsStepper from '../components/ServingsStepper.vue'

const recipe = ref(null)
const loading = ref(true)
const error = ref(null)
const servings = ref(1)
const added = ref(false)

const route = useRoute()

const loadRecipe = async () => {
  loading.value = true            
  error.value = null
  try {
    recipe.value = await getRecipe(route.params.id)
    servings.value = recipe.value.servings || 1
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(loadRecipe)

const scaledQuantity = (quantity) =>
  Math.round((quantity * servings.value) / (recipe.value.servings || 1) * 10) / 10



</script>

<template>
  <p v-if="loading" class="px-6 py-16 text-center text-muted-foreground">Chargement...</p>
  <p v-else-if="error" class="px-6 py-16 text-center text-muted-foreground">Erreur : {{ error }}</p>

  <div v-else-if="recipe" class="mx-auto max-w-[680px] pb-28">
    <div class="relative">
      <div class="flex h-[45vh] w-full items-center justify-center overflow-hidden bg-muted text-muted-foreground">
        <img v-if="recipe.image_url" :src="recipe.image_url" :alt="recipe.name" class="h-full w-full object-cover" />
        <UtensilsCrossed v-else :size="28" :stroke-width="1.5" />
      </div>
      <RouterLink
        to="/"
        class="absolute left-4 top-4 flex h-9 w-9 items-center justify-center rounded-full bg-background/90 text-foreground"
        aria-label="Retour aux recettes"
      >
        <ChevronLeft :size="20" :stroke-width="1.75" />
      </RouterLink>
    </div>

    <div class="px-6">
      <h1
        class="relative -mt-8 inline bg-primary px-2 py-0.5 font-display text-[28px] font-semibold leading-[1.35] text-foreground [box-decoration-break:clone] [-webkit-box-decoration-break:clone]"
      >
        {{ recipe.name }}
      </h1>
    </div>

    <div class="px-6 pt-4">
      <p v-if="recipe.tags?.length" class="text-[11px] font-medium uppercase tracking-[0.08em] text-muted-foreground">
        {{ recipe.tags.map((t) => t.name).join(' · ') }}
      </p>

      <div class="mt-4 flex items-center justify-between border-y border-border py-3">
        <p class="text-[13px] text-muted-foreground">{{ recipe.prep_time }} min</p>
        <ServingsStepper v-model="servings" />
      </div>

      <section class="mt-6">
        <h2 class="font-display text-[22px] font-semibold">Ingrédients</h2>
        <ul class="mt-3 space-y-2.5">
          <li
            v-for="line in recipe.ingredients"
            :key="line.ingredient.id"
            class="flex items-baseline justify-between text-[15px]"
          >
            <span>{{ line.ingredient.name }}</span>
            <span class="text-muted-foreground">{{ scaledQuantity(line.quantity) }} {{ line.ingredient.unit }}</span>
          </li>
        </ul>
      </section>

      <section class="mt-8">
        <h2 class="font-display text-[22px] font-semibold">Préparation</h2>
        <ol class="mt-3 space-y-4">
          <li v-for="ins in recipe.instructions" :key="ins.id" class="flex gap-3">
            <span class="font-display text-[15px] italic text-muted-foreground">{{ String(ins.step).padStart(2, '0') }}</span>
            <p class="text-[15px] leading-relaxed">{{ ins.instruction }}</p>
          </li>
        </ol>
      </section>
    </div>

    <div class="fixed inset-x-0 bottom-0 z-10 mx-auto max-w-[680px] border-t border-border bg-background px-6 py-3">
      <button
        type="button"
        class="flex h-11 w-full items-center justify-center gap-2 rounded text-[14px] font-medium transition-colors"
        :class="added ? 'border border-success-border bg-success text-success-foreground' : 'bg-primary text-primary-foreground'"
        @click="added = !added"
      >
        <component :is="added ? Check : Plus" :size="16" :stroke-width="2" />
        {{ added ? 'Ajoutée à votre liste' : 'Ajouter à la liste' }}
      </button>
    </div>
  </div>
</template>
