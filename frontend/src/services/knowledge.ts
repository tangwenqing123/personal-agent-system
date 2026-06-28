import { get, post } from './api';

// Types
export interface Terminology {
  id: number;
  book_id: number;
  term: string;
  definition: string;
  first_defined_chapter?: string;
  occurrence_count: number;
  related_terms: string[];
}

export interface Schema {
  id: number;
  book_id: number;
  name: string;
  description?: string;
  code_pattern?: string;
  occurrence_locations: string[];
  recurrence_count: number;
}

export interface MentalModel {
  id: number;
  book_id: number;
  name: string;
  input_description?: string;
  processing_steps: string;
  output_description?: string;
  side_effects?: string;
  boundary_conditions?: string;
  chapter_reference?: string;
}

export interface Framework {
  id: number;
  book_id: number;
  name: string;
  scope: string;
  content: string;
  location?: string;
  chapter_reference?: string;
}

export interface SearchResult {
  id: number;
  distance: number;
  book_id: number;
  chapter_number: string;
  chunk_text: string;
}

export interface SearchRequest {
  query: string;
  top_k?: number;
}

// Knowledge API
export const knowledgeApi = {
  // Terminologies
  getTerminologies: (bookId: number, params?: { page?: number; page_size?: number; keyword?: string }) =>
    get<{ items: Terminology[]; total: number }>(`/books/${bookId}/terminologies`, { params }),

  // Schemas
  getSchemas: (bookId: number) =>
    get<{ items: Schema[]; total: number }>(`/books/${bookId}/schemas`),

  // Mental Models
  getMentalModels: (bookId: number) =>
    get<{ items: MentalModel[]; total: number }>(`/books/${bookId}/mental-models`),

  // Frameworks
  getFrameworks: (bookId: number) =>
    get<{ items: Framework[]; total: number }>(`/books/${bookId}/frameworks`),

  // Vector Search
  search: (bookId: number, data: SearchRequest) =>
    post<{ results: SearchResult[] }>(`/books/${bookId}/search`, data),
};
