import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { selectionApi, SelectionCreate } from '../services/selection';

export function useSelections(params?: { page?: number; page_size?: number; status?: string; type?: string }) {
  return useQuery({
    queryKey: ['selections', params],
    queryFn: () => selectionApi.list(params),
  });
}

export function useCreateSelection() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (data: SelectionCreate) => selectionApi.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['selections'] });
    },
  });
}

export function useApproveSelection() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, approved, comment }: { id: number; approved: boolean; comment?: string }) =>
      selectionApi.approve(id, { approved, comment }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['selections'] });
    },
  });
}

export function useUpdateSelectionStatus() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, status }: { id: number; status: string }) =>
      selectionApi.updateStatus(id, status),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['selections'] });
    },
  });
}
