import { useQuery, useMutation } from '@tanstack/react-query';
import { distributeApi, DistributeRequest } from '../services/distribute';

export function useDistribute() {
  return useMutation({
    mutationFn: ({ contentType, contentId, data }: { contentType: string; contentId: number; data: DistributeRequest }) =>
      distributeApi.distribute(contentType, contentId, data),
  });
}

export function useDistributeStatus(taskId: string) {
  return useQuery({
    queryKey: ['distribute-status', taskId],
    queryFn: () => distributeApi.getStatus(taskId),
    enabled: !!taskId,
    refetchInterval: 5000, // Poll every 5 seconds
  });
}

export function useDistributeHistory(params?: { content_type?: string; platform?: string; page?: number }) {
  return useQuery({
    queryKey: ['distribute-history', params],
    queryFn: () => distributeApi.getHistory(params),
  });
}
