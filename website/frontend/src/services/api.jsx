import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  // Get health status
  getHealth: () => api.get('/health'),

  // Get dashboard statistics
  getStats: () => api.get('/stats'),

  // Get model information
  getModelInfo: () => api.get('/model-info'),

  // Get feature statistics for form validation
  getFeatureStats: () => api.get('/feature-stats'),

  // Get dataset with pagination
  getDataset: (page = 1, limit = 20) => api.get('/dataset', { params: { page, limit } }),

  // Make single prediction
  predict: (data) => api.post('/predict', data),

  // Make batch predictions
  predictBatch: (records) => api.post('/predict-batch', { records }),
};

export default api;
