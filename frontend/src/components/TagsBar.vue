<script setup>
import { getTags} from '../api/tags.js'
import { ref, onMounted } from 'vue'

const tags = ref([])
const emit = defineEmits(['selected_tag'])
const error = ref(null)
const selected = ref(null)

onMounted(async () => {
    try {
        tags.value = await getTags()
    } catch(e) {
        error.value = e.message
    } 
})


</script>

<template>
    <div class="mt-3 flex gap-2"
        >
        <button 
        v-for="tag in tags" :key="tag.id"
                type="button"
                class="rounded px-3 py-1.5 text-[11px] font-medium uppercase tracking-[0.06em] transition-colors border border-foreground/70 text-foreground"
                :class="tag.id == selected
                    ? 'bg-success text-success-foreground border border-success-border'
                    : 'bg-primary text-primary-foreground'
                    "
                @click="emit('selected_tag',tag.id), selected = tag.id"
                >
                    
                    {{ tag.name}}
                </button>
    </div>

</template>