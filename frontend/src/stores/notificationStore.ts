import { create } from 'zustand';

interface Notification {
  id: string;
  type: 'success' | 'error' | 'warning' | 'info';
  title: string;
  message?: string;
  duration?: number;
}

interface NotificationState {
  notifications: Notification[];
  addNotification: (notification: Omit<Notification, 'id'>) => string;
  removeNotification: (id: string) => void;
  clearAll: () => void;
}

let notificationId = 0;

export const useNotificationStore = create<NotificationState>((set) => ({
  notifications: [],
  addNotification: (notification) => {
    const id = `notification-${++notificationId}`;
    const newNotification: Notification = {
      ...notification,
      id,
      duration: notification.duration ?? 5000,
    };

    set((state) => ({
      notifications: [...state.notifications, newNotification],
    }));

    // Auto-remove after duration
    if (newNotification.duration && newNotification.duration > 0) {
      setTimeout(() => {
        set((state) => ({
          notifications: state.notifications.filter((n) => n.id !== id),
        }));
      }, newNotification.duration);
    }

    return id;
  },
  removeNotification: (id) =>
    set((state) => ({
      notifications: state.notifications.filter((n) => n.id !== id),
    })),
  clearAll: () => set({ notifications: [] }),
}));

// Toast helpers
export const toast = {
  success: (title: string, message?: string) =>
    useNotificationStore.getState().addNotification({
      type: 'success',
      title,
      message,
    }),
  error: (title: string, message?: string) =>
    useNotificationStore.getState().addNotification({
      type: 'error',
      title,
      message,
    }),
  warning: (title: string, message?: string) =>
    useNotificationStore.getState().addNotification({
      type: 'warning',
      title,
      message,
    }),
  info: (title: string, message?: string) =>
    useNotificationStore.getState().addNotification({
      type: 'info',
      title,
      message,
    }),
};
