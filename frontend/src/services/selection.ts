import { get, post, put } from './api';

// Selection Types
export interface TopicSelection {
  id: number;
  title: string;
  type: 'article' | 'video' | 'image' | 'multi';
  source: 'knowledge_base' | 'hot_topic' | 'manual';
  status: 'draft' | 'approved' | 'in_progress' | 'completed' | 'published';
  priority: number;
  related_book_title?: string;
  related_topic_title?: string;
  created_at: string;
}

export interface SelectionCreate {
  title: string;
  type?: string;
  source?: string;
  related_book_id?: number;
  related_topic_id?: number;
  priority?: number;
}

export interface ApprovalRequest {
  approved: boolean;
  comment?: string;
}

// Selection API
export const selectionApi = {
  list: (params?: { page?: number; page_size?: number; status?: string; type?: string }) =>
    get<{ items: TopicSelection[]; total: number }>('/selection', { params }),

  create: (data: SelectionCreate) =>
    post<TopicSelection>('/selection/create', data),

  approve: (id: number, data: ApprovalRequest) =>
    put(`/selection/${id}/approve`, data),

  updateStatus: (id: number, status: string) =>
    put(`/selection/${id}/status`, { status }),
};
