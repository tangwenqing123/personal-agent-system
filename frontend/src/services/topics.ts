import { get, post } from './api';

// Hot Topic Types
export interface HotTopic {
  id: number;
  topic: string;
  heat_score: number;
  category?: string;
  trend: 'up' | 'down' | 'stable';
  source: string;
  created_at: string;
}

export interface TrackTopicRequest {
  topic: string;
  source: string;
}

// Topics API
export const topicsApi = {
  getHot: (params?: { page?: number; page_size?: number; category?: string; days?: number }) =>
    get<{ items: HotTopic[]; total: number }>('/topics/hot', { params }),

  track: (data: TrackTopicRequest) =>
    post<{ success: boolean; id: number }>('/topics/track', data),
};
