const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function getRecipe(recipe_id) {

    const response = await fetch(`${API_URL}/recipe/${recipe_id}`)
    
    if (!response.ok) {
        throw new Error(`HTTP error! Status : ${response.status}`)
    }
    return await response.json()
}

