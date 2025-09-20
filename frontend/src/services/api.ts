import axios from 'axios';
import { 
  User, 
  UserCreate, 
  UserLogin, 
  Sweet, 
  SweetCreate, 
  SweetUpdate, 
  SweetSearch, 
  PurchaseRequest, 
  RestockRequest, 
  AuthResponse 
} from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: async (userData: UserCreate): Promise<User> => {
    const response = await api.post('/api/auth/register', userData);
    return response.data;
  },

  login: async (credentials: UserLogin): Promise<AuthResponse> => {
    const formData = new FormData();
    formData.append('username', credentials.username);
    formData.append('password', credentials.password);
    
    const response = await api.post('/api/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    return response.data;
  },
};

// Sweets API
export const sweetsAPI = {
  getAllSweets: async (): Promise<Sweet[]> => {
    const response = await api.get('/api/sweets');
    return response.data;
  },

  getSweetById: async (id: string): Promise<Sweet> => {
    const response = await api.get(`/api/sweets/${id}`);
    return response.data;
  },

  createSweet: async (sweetData: SweetCreate): Promise<Sweet> => {
    const response = await api.post('/api/sweets', sweetData);
    return response.data;
  },

  updateSweet: async (id: string, sweetData: SweetUpdate): Promise<Sweet> => {
    const response = await api.put(`/api/sweets/${id}`, sweetData);
    return response.data;
  },

  deleteSweet: async (id: string): Promise<void> => {
    await api.delete(`/api/sweets/${id}`);
  },

  searchSweets: async (searchParams: SweetSearch): Promise<Sweet[]> => {
    const params = new URLSearchParams();
    if (searchParams.name) params.append('name', searchParams.name);
    if (searchParams.category) params.append('category', searchParams.category);
    if (searchParams.min_price !== undefined) params.append('min_price', searchParams.min_price.toString());
    if (searchParams.max_price !== undefined) params.append('max_price', searchParams.max_price.toString());
    
    const response = await api.get(`/api/sweets/search?${params.toString()}`);
    return response.data;
  },

  purchaseSweet: async (id: string, quantity: number): Promise<Sweet> => {
    const response = await api.post(`/api/sweets/${id}/purchase`, { quantity });
    return response.data;
  },

  restockSweet: async (id: string, quantity: number): Promise<Sweet> => {
    const response = await api.post(`/api/sweets/${id}/restock`, { quantity });
    return response.data;
  },
};

export default api;
