const API_URL = "http://localhost:3333/api/v1";

export async function getMyConversations() {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/messages/my`, {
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

export async function getNgoConversations() {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/messages`, {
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

export async function getMessagesByAdoption(adoptionId: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/messages/adoption/${adoptionId}`, {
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

export async function sendMessage(adoptionId: string, content: string) {
  const token = localStorage.getItem('token');

  const response = await fetch(`${API_URL}/messages`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ adoptionId, content }),
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.message);
  }

  return result.data;
}