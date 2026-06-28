import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { topicsApi, HotTopic } from '../services/topics';

export function useHotTopics(params?: { page?: number; page_size?: number; category?: string; days?: number }) {
  return useQuery({
    queryKey: ['hot-topics', params],
    queryFn: () => topicsApi.getHot(params),
  });
}

export function useTrackTopic() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: topicsApi.track,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['hot-topics'] });
    },
  });
}
