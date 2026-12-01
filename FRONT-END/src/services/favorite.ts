const API_URL = 'http://localhost:3333/api/v1';

export async function getFavorites() {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/favorites`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message);
  }

  return result.data;
}

export async function addFavorite(animalId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/favorites/${animalId}`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message);
  }

  return result.data;
}

export async function removeFavorite(animalId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/favorites/${animalId}`, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    let message = 'Erro ao remover favorito.';

    try {
      const result = await response.json();
      message = result.message || message;
    } catch {
      
    }

    throw new Error(message);
  }
}