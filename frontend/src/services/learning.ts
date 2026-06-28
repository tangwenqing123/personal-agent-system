import { get, post } from './api';

// Learning Types
export interface LearningPath {
  book_id: number;
  book_title: string;
  elements: LearningElement[];
  total_elements: number;
}

export interface LearningElement {
  type: string;
  id: number;
  title: string;
  order: number;
  dependencies: string[];
}

export interface TodayLearning {
  review_items: LearningItem[];
  new_items: LearningItem[];
}

export interface LearningItem {
  element_type: string;
  element_id: number;
  title: string;
  due_date?: string;
  review_count?: number;
}

export interface LearningStats {
  total_learned: number;
  total_mastered: number;
  total_reviewing: number;
  streak_days: number;
  this_week: {
    new_count: number;
    review_count: number;
    accuracy: number;
  };
}

export interface ReviewRequest {
  element_type: string;
  element_id: number;
  result: 'correct' | 'incorrect' | 'skip';
}

// Learning API
export const learningApi = {
  getPath: (bookId: number) =>
    get<LearningPath>(`/learning/path/${bookId}`),

  getToday: () =>
    get<TodayLearning>('/learning/today'),

  getStats: () =>
    get<LearningStats>('/learning/stats'),

  submitReview: (data: ReviewRequest) =>
    post('/learning/review', data),
};
