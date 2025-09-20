export interface User {
  id: string;
  username: string;
  email: string;
  is_admin: boolean;
  created_at: string;
  updated_at: string;
}

export interface Sweet {
  id: string;
  name: string;
  category: string;
  price: number;
  quantity: number;
  description?: string;
  created_at: string;
  updated_at: string;
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
}

export interface UserLogin {
  username: string;
  password: string;
}

export interface SweetCreate {
  name: string;
  category: string;
  price: number;
  quantity: number;
  description?: string;
}

export interface SweetUpdate {
  name?: string;
  category?: string;
  price?: number;
  quantity?: number;
  description?: string;
}

export interface SweetSearch {
  name?: string;
  category?: string;
  min_price?: number;
  max_price?: number;
}

export interface PurchaseRequest {
  quantity: number;
}

export interface RestockRequest {
  quantity: number;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
}
