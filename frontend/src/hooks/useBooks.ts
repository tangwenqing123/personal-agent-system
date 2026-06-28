import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { booksApi, Book, BookCreate, BookDetail } from '../services/books';

export function useBooks(params?: { page?: number; page_size?: number; status?: string; keyword?: string }) {
  return useQuery({
    queryKey: ['books', params],
    queryFn: () => booksApi.list(params),
  });
}

export function useBook(id: number) {
  return useQuery({
    queryKey: ['book', id],
    queryFn: () => booksApi.get(id),
    enabled: !!id,
  });
}

export function useCreateBook() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (data: BookCreate) => booksApi.create(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['books'] });
    },
  });
}

export function useUpdateBook() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: Partial<BookCreate> }) =>
      booksApi.update(id, data),
    onSuccess: (_, { id }) => {
      queryClient.invalidateQueries({ queryKey: ['books'] });
      queryClient.invalidateQueries({ queryKey: ['book', id] });
    },
  });
}

export function useDeleteBook() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => booksApi.delete(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['books'] });
    },
  });
}

export function useProcessBook() {
  return useMutation({
    mutationFn: (id: number) => booksApi.process(id),
  });
}
