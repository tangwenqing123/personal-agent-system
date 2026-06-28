import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface BookFilters {
  status: string | null;
  keyword: string;
}

interface BooksState {
  filters: BookFilters;
  selectedBookId: number | null;
  setFilters: (filters: Partial<BookFilters>) => void;
  clearFilters: () => void;
  setSelectedBookId: (id: number | null) => void;
}

export const useBooksStore = create<BooksState>()(
  persist(
    (set) => ({
      filters: {
        status: null,
        keyword: '',
      },
      selectedBookId: null,
      setFilters: (filters) =>
        set((state) => ({
          filters: { ...state.filters, ...filters },
        })),
      clearFilters: () =>
        set({
          filters: { status: null, keyword: '' },
        }),
      setSelectedBookId: (id) => set({ selectedBookId: id }),
    }),
    {
      name: 'books-filters',
    }
  )
);
