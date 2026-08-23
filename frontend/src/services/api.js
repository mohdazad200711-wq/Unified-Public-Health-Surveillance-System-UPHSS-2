import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000,
});

// Attach JWT token if stored
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('uphss_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const api = {
  // Auth
  login: async (email, password) => {
    const res = await apiClient.post('/auth/login', { email, password });
    return res.data;
  },
  register: async (userData) => {
    const res = await apiClient.post('/auth/register', userData);
    return res.data;
  },
  getMe: async () => {
    const res = await apiClient.get('/auth/me');
    return res.data;
  },

  // Dashboard
  getDashboardSummary: async () => {
    const res = await apiClient.get('/dashboard/summary');
    return res.data;
  },

  // Surveillance Trends
  getSurveillanceTrends: async (area = 'All') => {
    const res = await apiClient.get('/surveillance/trends', { params: { area } });
    return res.data;
  },
  importSurveillanceCsv: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const res = await apiClient.post('/surveillance/import-csv', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return res.data;
  },

  // Outbreak ML
  predictOutbreak: async (data) => {
    const res = await apiClient.post('/outbreak/predict', data);
    return res.data;
  },
  getAlerts: async (status = 'ALL', severity = 'ALL') => {
    const res = await apiClient.get('/outbreak/alerts', { params: { status, severity } });
    return res.data;
  },
  updateAlertStatus: async (alertId, status, reviewer_notes = '') => {
    const res = await apiClient.put(`/outbreak/alerts/${alertId}/status`, {
      status,
      reviewer_notes,
    });
    return res.data;
  },

  // Medical Imaging
  screenXray: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const res = await apiClient.post('/imaging/xray', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return res.data;
  },

  // NLP Adverse Events
  analyzeAdverseEvent: async (text, source = 'Clinical Note') => {
    const res = await apiClient.post('/nlp/adverse-event', { text, source });
    return res.data;
  },

  // Governance & Models
  getRegisteredModels: async () => {
    const res = await apiClient.get('/governance/models');
    return res.data;
  },
  getAuditLogs: async (limit = 50) => {
    const res = await apiClient.get('/governance/audit-logs', { params: { limit } });
    return res.data;
  },
};

export default apiClient;
