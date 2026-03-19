import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

console.log('API Base URL:', API_BASE_URL);

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadCSV = async (file, email = null) => {
  const formData = new FormData();
  formData.append('file', file);
  if (email) {
    formData.append('email', email);
  }

  console.log('Uploading to:', `${API_BASE_URL}/jobs/upload`);
  console.log('File:', file.name, 'Size:', file.size);
  
  try {
    const response = await api.post('/jobs/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    console.log('Upload response:', response.data);
    return response.data;
  } catch (error) {
    console.error('Upload error details:', {
      message: error.message,
      response: error.response?.data,
      status: error.response?.status,
    });
    throw error;
  }
};

export const getJob = async (jobId) => {
  const response = await api.get(`/jobs/${jobId}`);
  return response.data;
};

export const listJobs = async (skip = 0, limit = 10) => {
  const response = await api.get('/jobs', {
    params: { skip, limit },
  });
  return response.data;
};

export const downloadReport = (jobId, filename) => {
  return `${API_BASE_URL}/jobs/${jobId}/download/${filename}`;
};

export default api;
