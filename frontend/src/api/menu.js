const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function addToMenu(access_token, recipe_id, servings) {
    const response = await fetch(`${API_URL}/menu`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            authorization: `Bearer ${access_token}`
        },
        body: JSON.stringify({ recipe_id: recipe_id, servings }),
    })
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
    }
    return await response.json()  
}
;