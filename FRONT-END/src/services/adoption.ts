const API_URL = 'http://localhost:3333/api/v1';

export async function createAdoption(animalId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ animalId }),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message);
  }

  return result.data;
}

export async function getMyAdoptions() {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions/my`, {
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

export async function getNgoAdoptions() {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions`, {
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

export async function approveAdoption(adoptionId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions/${adoptionId}/approve`, {
    method: 'PATCH',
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

export async function rejectAdoption(adoptionId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions/${adoptionId}/reject`, {
    method: 'PATCH',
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

export async function cancelAdoption(adoptionId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/adoptions/${adoptionId}/cancel`, {
    method: 'PATCH',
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