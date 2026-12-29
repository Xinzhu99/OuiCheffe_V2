// URL de base du back (sans /tags, sans /auth)
const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function login(email, password) {
  // back utilise OAuth2PasswordRequestForm :
  // il attend un FORMULAIRE (pas du JSON), avec le champ "username" (et pas "email")
  const form = new URLSearchParams()
  form.append('username', email)
  form.append('password', password)

  const response = await fetch(`${BASE_URL}/auth/login`, {
    method: 'POST',
    body: form,                 
    credentials: 'include',     // autorise le navigateur à ENREGISTRER le cookie refresh_token
  })

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }
  return await response.json()  // → { access_token: "...", token_type: "bearer" }
}

export async function getCurrentUser(accessToken) {
  const response = await fetch(`${BASE_URL}/users/get/me`, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${accessToken}`
    },
  })
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }
  return await response.json()  // → { id: ..., email: ..., name: ... } 
}

export async function refresh() {
  const response = await fetch(`${BASE_URL}/auth/refresh`, {
    method: 'POST',
    credentials: 'include',   // ICI c'est utile : l'URL commence par /auth → le cookie part
  })
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }
  return await response.json()   // → { access_token: "..." }
}

export async function register(email, password, name) {
  const response = await fetch(`${BASE_URL}/auth/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ email, password, name })
  })
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  } 
  return await response.json()  // → { id: ..., email: ..., name: ... 
  
}

export async function logout() {
  const response = await fetch(`${BASE_URL}/auth/logout`, {
    method: 'POST',
    credentials: 'include',   // ICI c'est utile : l'URL commence par /auth → le cookie part
  })
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }
}

export async function changePassword(oldPassword, newPassword, accessToken) {
  const response = await fetch(`${BASE_URL}/users/me/password`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${accessToken}`
    },
    body: JSON.stringify({ old_password: oldPassword, new_password: newPassword })
  })
  if (!response.ok) {
    throw new Error(response.status == 400 ? "Mot de passe actuel incorrect" : `HTTP error! status: ${response.status}`)
  }
}

export async function updateName(name, accessToken) {
  const response = await fetch(`${BASE_URL}/users/me/name`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${accessToken}`
    },
    body: JSON.stringify({ name })
  })
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`)
  }
  return await response.json()
}
