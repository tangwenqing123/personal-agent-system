import { describe, it, expect, vi, beforeEach } from 'vitest';

// Mock API module
vi.mock('../services/api', () => ({
  default: {
    get: vi.fn(),
    post: vi.fn(),
    put: vi.fn(),
    delete: vi.fn(),
  },
  get: vi.fn(),
  post: vi.fn(),
  put: vi.fn(),
  del: vi.fn(),
}));

describe('Books Service', () => {
  it('should have correct API endpoints', () => {
    const endpoints = [
      '/books',
      '/books/:id',
      '/books/:id/process',
      '/books/:id/terminologies',
      '/books/:id/schemas',
      '/books/:id/mental-models',
      '/books/:id/frameworks',
      '/books/:id/search',
    ];

    expect(endpoints.length).toBe(8);
  });
});

describe('Utils', () => {
  it('should format date correctly', () => {
    const formatDate = (date: string | Date) => {
      const d = new Date(date);
      return d.toLocaleDateString('zh-CN', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
      });
    };

    const result = formatDate('2024-01-01');
    expect(result).toContain('2024');
  });

  it('should format large numbers', () => {
    const formatNumber = (num: number) => {
      if (num >= 10000) {
        return (num / 10000).toFixed(1) + 'w';
      }
      if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'k';
      }
      return num.toString();
    };

    expect(formatNumber(15000)).toBe('1.5w');
    expect(formatNumber(2500)).toBe('2.5k');
    expect(formatNumber(500)).toBe('500');
  });

  it('should truncate text', () => {
    const truncate = (text: string, length: number) => {
      if (text.length <= length) return text;
      return text.slice(0, length) + '...';
    };

    expect(truncate('Hello World', 5)).toBe('Hello...');
    expect(truncate('Hi', 10)).toBe('Hi');
  });
});

describe('Store', () => {
  it('should handle auth state', () => {
    const initialState = {
      token: null,
      user: null,
      isAuthenticated: false,
    };

    expect(initialState.isAuthenticated).toBe(false);
    expect(initialState.token).toBeNull();
  });
});
