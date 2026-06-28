import { get, post, put } from './api';

// Content Types
export interface Article {
  id: number;
  title: string;
  content: string;
  outline: string[];
  word_count: number;
  status: 'draft' | 'reviewing' | 'approved' | 'published';
}

export interface ArticleCreate {
  topic_id: number;
  outline?: string[];
  style?: string;
}

export interface ImageCreate {
  prompt: string;
  style?: string;
  size?: string;
}

export interface VideoCreate {
  topic_id: number;
  duration?: number;
  style?: string;
}

export interface ContentUpdate {
  title: string;
  content: string;
}

// Content API
export const contentApi = {
  createArticle: (data: ArticleCreate) =>
    post<Article>('/content/article', data),

  createImage: (data: ImageCreate) =>
    post<{ success: boolean; image_url: string }>('/content/image', data),

  createVideo: (data: VideoCreate) =>
    post<{ success: boolean; script: string }>('/content/video', data),

  updateContent: (type: string, id: number, data: ContentUpdate) =>
    put(`/content/${type}/${id}`, data),
};
