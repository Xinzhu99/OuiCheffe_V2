<script setup>
import { getTags} from '../api/tags.js'
import { ref, onMounted } from 'vue'

const tags = ref([])
const error = ref(null)
const selected = defineModel({ default: null })

onMounted(async () => {
    try {
        tags.value = await getTags()
    } catch(e) {
        error.value = e.message
    }
})

const toggleTag = (id) => {
    selected.value = selected.value === id ? null : id
}


</script>

<template>
    <div class="mt-3 flex gap-2"
        >
        <button 
        v-for="tag in tags" :key="tag.id"
                type="button"
                class="rounded px-3 py-1.5 text-[11px] font-medium uppercase tracking-[0.06em] transition-colors"
                :class="selected === tag.id ? 'bg-primary text-primary-foreground' : 'border border-foreground/70 text-foreground'"
                @click="toggleTag(tag.id)"
                >
                    
                    {{ tag.name}}
                </button>
    </div>

</template>