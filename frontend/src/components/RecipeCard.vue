<script setup>
import { ref } from 'vue'
import { UtensilsCrossed } from '@lucide/vue'
import {useAuthStore} from '../stores/auth.js'
import {useRouter} from 'vue-router'
import { addToMenu } from '../api/menu.js'

const auth = useAuthStore()
const router = useRouter()

const props = defineProps({
  recipe: { type: Object, required: true },
  index: { type: Number, required: true },
})

const selected = ref(false)
const emit = defineEmits(['selected_recipe'])

const addError = ref(null)

// feature add to menu
const onAdd = async ()=> {
  if (!auth.isLoggedIn) {
    router.push('/login')
    addError.value = null
  } else {
    try {
      await addToMenu(auth.accessToken, props.recipe.id, props.recipe.servings)
      selected.value = true
    } catch (e) {
      addError.value = 'Erreur lors de l\'ajout à la liste.'
    }
  }
}
</script>

<template>
    <article 
        class="border-b border-border py-3 first:pt-0 last:border-b-0"
        @click="emit('selected_recipe',recipe.id)"
    >
        <div class="grid grid-cols-2 items-center gap-3">
            <div class="flex min-w-0 flex-col gap-1.5">
                <span class="font-display text-[34px] leading-none">
                    {{  String(index).padStart(2, '0') }}

                </span>
                <h3 class="font-display text-[20px] leading-snug line-clamp-2">
                    {{ props.recipe.name }}
                </h3>
                <p class="text-[12px] text-muted-foreground">
                    {{ props.recipe.prep_time }} min · {{props.recipe.servings}} couverts  
                </p>
                <p class="text-[12px] text-muted-foreground">
                    {{  props.recipe.tags.map(t=>t.name).join(', ') }} 
                </p>

                <button 
                    type="button"
                    class="inline-flex h-10 w-fit items-center gap-1.5 rounded px-3.5 text-[14px] font-medium"

                    :class="selected
                        ? 'bg-success text-success-foreground border border-success-border'
                        : 'bg-primary text-primary-foreground'"
                    @click.stop="onAdd">
                    
                    {{ selected ? 'Ajouté' : 'Ajouter' }}
                </button>
            </div>

            <div class="mr-1 flex aspect-[4/3] items-center justify-center overflow-hidden bg-muted text-muted-foreground">
                <img
                    v-if="recipe.image_url"
                    :src="recipe.image_url"
                    :alt="recipe.name"
                    class="h-full w-full object-cover"
                    loading="lazy"
                />
                <UtensilsCrossed v-else :size="28" :stroke-width="1.5" />
            </div>
        </div>

    </article>
</template>