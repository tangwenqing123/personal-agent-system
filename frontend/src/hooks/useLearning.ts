import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { learningApi } from '../services/learning';

export function useLearningPath(bookId: number) {
  return useQuery({
    queryKey: ['learning-path', bookId],
    queryFn: () => learningApi.getPath(bookId),
    enabled: !!bookId,
  });
}

export function useTodayLearning() {
  return useQuery({
    queryKey: ['today-learning'],
    queryFn: () => learningApi.getToday(),
  });
}

export function useLearningStats() {
  return useQuery({
    queryKey: ['learning-stats'],
    queryFn: () => learningApi.getStats(),
  });
}

export function useSubmitReview() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: learningApi.submitReview,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['learning-stats'] });
      queryClient.invalidateQueries({ queryKey: ['today-learning'] });
    },
  });
}
