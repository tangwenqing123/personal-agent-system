import { get, post } from './api';

// Auth Types
export interface User {
  id: number;
  username: string;
  email: string;
  role: string;
  created_at: string;
}

export interface LoginRequest {
  username: string;
  password: string;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
}

export interface Token {
  access_token: string;
  token_type: string;
  expires_in: number;
}

// Auth API
export const authApi = {
  login: (data: LoginRequest) =>
    post<Token>('/auth/login', data),

  register: (data: RegisterRequest) =>
    post<User>('/auth/register', data),

  me: () => get<User>('/auth/me'),
};
