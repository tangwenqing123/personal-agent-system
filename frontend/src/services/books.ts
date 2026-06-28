import { get, post, put, del } from './api';

// Types
export interface Book {
  id: number;
  title: string;
  author?: string;
  isbn?: string;
  cover_url?: string;
  summary?: string;
  total_chapters?: number;
  status: string;
  vector_status: string;
  created_at: string;
  updated_at?: string;
}

export interface BookDetail extends Book {
  total_terminologies: number;
  total_schemas: number;
  total_mental_models: number;
  total_frameworks: number;
}

export interface BookCreate {
  title: string;
  author?: string;
  isbn?: string;
  cover_url?: string;
  summary?: string;
  file_url?: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
}

// Books API
export const booksApi = {
  list: (params?: { page?: number; page_size?: number; status?: string; keyword?: string }) =>
    get<PaginatedResponse<Book>>('/books', { params }),

  get: (id: number) => get<BookDetail>(`/books/${id}`),

  create: (data: BookCreate) => post<Book>('/books', data),

  update: (id: number, data: Partial<BookCreate>) => put<Book>(`/books/${id}`, data),

  delete: (id: number) => del(`/books/${id}`),

  process: (id: number) => post(`/books/${id}/process`),

  getProcessStatus: (id: number) => get(`/books/${id}/process/status`),
};
