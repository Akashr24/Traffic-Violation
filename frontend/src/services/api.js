import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Health check
export const healthCheck = async () => {
  try {
    const response = await api.get('/');
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    throw error;
  }
};

// Add violation
export const addViolation = async (plate, violationType) => {
  try {
    const response = await api.post('/violation', null, {
      params: { plate, type: violationType },
    });
    return response.data;
  } catch (error) {
    console.error('Failed to add violation:', error);
    throw error;
  }
};

// Get congestion prediction
export const getCongestionPrediction = async () => {
  try {
    const response = await api.get('/predict');
    return response.data;
  } catch (error) {
    console.error('Failed to get prediction:', error);
    throw error;
  }
};

// Chat with RAG
export const chatWithRAG = async (question) => {
  try {
    const response = await api.get('/chat', {
      params: { q: question },
    });
    return response.data;
  } catch (error) {
    console.error('Failed to chat:', error);
    throw error;
  }
};

export default api;
