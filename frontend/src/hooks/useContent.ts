import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { contentApi, ArticleCreate, ImageCreate, VideoCreate } from '../services/content';

export function useCreateArticle() {
  return useMutation({
    mutationFn: (data: ArticleCreate) => contentApi.createArticle(data),
  });
}

export function useCreateImage() {
  return useMutation({
    mutationFn: (data: ImageCreate) => contentApi.createImage(data),
  });
}

export function useCreateVideo() {
  return useMutation({
    mutationFn: (data: VideoCreate) => contentApi.createVideo(data),
  });
}

export function useUpdateContent() {
  return useMutation({
    mutationFn: ({ type, id, data }: { type: string; id: number; data: { title: string; content: string } }) =>
      contentApi.updateContent(type, id, data),
  });
}
