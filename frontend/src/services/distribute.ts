import { get, post } from './api';

// Distribution Types
export interface DistributeTask {
  platform: string;
  status: string;
  task_id: string;
}

export interface DistributeRequest {
  platforms: string[];
  schedule_time?: string;
}

export interface DistributeStatus {
  task_id: string;
  platform: string;
  status: 'pending' | 'success' | 'failed';
  external_id?: string;
  published_at?: string;
}

export interface DistributionRecord {
  id: number;
  title: string;
  platform: string;
  status: string;
  time: string;
}

// Distribution API
export const distributeApi = {
  distribute: (contentType: string, contentId: number, data: DistributeRequest) =>
    post<{ tasks: DistributeTask[] }>(`/distribute/${contentType}/${contentId}`, data),

  getStatus: (taskId: string) =>
    get<DistributeStatus>(`/distribute/status/${taskId}`),

  getHistory: (params?: { content_type?: string; platform?: string; page?: number }) =>
    get<{ items: DistributionRecord[]; total: number }>('/distribute/history', { params }),
};
