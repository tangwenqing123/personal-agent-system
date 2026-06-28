import { get } from './api';

// Feedback Types
export interface OverviewData {
  total_articles: number;
  total_views: number;
  total_likes: number;
  total_comments: number;
  total_shares: number;
}

export interface TrendData {
  date: string;
  views: number;
  likes: number;
  comments: number;
}

export interface Analytics {
  overview: OverviewData;
  trend: TrendData[];
}

export interface PlatformData {
  platform: string;
  views: number;
  likes: number;
  comments: number;
}

export interface Performance {
  content_id: number;
  views: number;
  likes: number;
  comments: number;
  shares: number;
  platforms: PlatformData[];
}

export interface LearningBookData {
  book_id: number;
  book_title: string;
  learned_elements: number;
  mastered_elements: number;
  completion_rate: number;
}

export interface LearningFeedback {
  books: LearningBookData[];
  total_mastery: number;
}

// Feedback API
export const feedbackApi = {
  getAnalytics: (params?: { start_date?: string; end_date?: string }) =>
    get<Analytics>('/feedback/analytics', { params }),

  getPerformance: (contentType: string, contentId: number) =>
    get<Performance>(`/feedback/performance/${contentType}/${contentId}`),

  getLearningFeedback: () =>
    get<LearningFeedback>('/feedback/learning'),
};
