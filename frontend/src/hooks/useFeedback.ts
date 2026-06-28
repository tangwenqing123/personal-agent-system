import { useQuery } from '@tanstack/react-query';
import { feedbackApi } from '../services/feedback';

export function useAnalytics(params?: { start_date?: string; end_date?: string }) {
  return useQuery({
    queryKey: ['analytics', params],
    queryFn: () => feedbackApi.getAnalytics(params),
  });
}

export function usePerformance(contentType: string, contentId: number) {
  return useQuery({
    queryKey: ['performance', contentType, contentId],
    queryFn: () => feedbackApi.getPerformance(contentType, contentId),
    enabled: !!contentType && !!contentId,
  });
}

export function useLearningFeedback() {
  return useQuery({
    queryKey: ['learning-feedback'],
    queryFn: () => feedbackApi.getLearningFeedback(),
  });
}
