import { useEffect, useRef, useCallback, useState } from 'react';

type MessageHandler = (data: any) => void;

interface UseWebSocketOptions {
  url?: string;
  onOpen?: () => void;
  onClose?: () => void;
  onError?: (error: Event) => void;
  onMessage?: MessageHandler;
  reconnect?: boolean;
  reconnectInterval?: number;
}

export function useWebSocket(options: UseWebSocketOptions = {}) {
  const {
    onOpen,
    onClose,
    onError,
    onMessage,
    reconnect = true,
    reconnectInterval = 3000,
  } = options;

  const wsRef = useRef<WebSocket | null>(null);
  const [isConnected, setIsConnected] = useState(false);
  const [lastMessage, setLastMessage] = useState<any>(null);
  const handlersRef = useRef<Record<string, MessageHandler>>({});

  const connect = useCallback(() => {
    const wsUrl = import.meta.env.VITE_WS_URL || 'ws://localhost:8000/ws';
    const ws = new WebSocket(wsUrl);

    ws.onopen = () => {
      setIsConnected(true);
      onOpen?.();
    };

    ws.onclose = () => {
      setIsConnected(false);
      onClose?.();

      if (reconnect) {
        setTimeout(connect, reconnectInterval);
      }
    };

    ws.onerror = (error) => {
      onError?.(error);
    };

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        setLastMessage(data);

        // Route to specific handler
        if (data.type && handlersRef.current[data.type]) {
          handlersRef.current[data.type](data);
        }

        onMessage?.(data);
      } catch (e) {
        console.error('Failed to parse WebSocket message:', e);
      }
    };

    wsRef.current = ws;
  }, [reconnect, reconnectInterval, onOpen, onClose, onError, onMessage]);

  const disconnect = useCallback(() => {
    wsRef.current?.close();
    wsRef.current = null;
    setIsConnected(false);
  }, []);

  const send = useCallback((data: any) => {
    if (wsRef.current?.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify(data));
    }
  }, []);

  const subscribe = useCallback((event: string, handler: MessageHandler) => {
    handlersRef.current[event] = handler;
    return () => {
      delete handlersRef.current[event];
    };
  }, []);

  useEffect(() => {
    connect();
    return () => disconnect();
  }, [connect, disconnect]);

  return {
    isConnected,
    lastMessage,
    send,
    subscribe,
    connect,
    disconnect,
  };
}

// Specific hooks for different features
export function useBookUpdates(bookId: number) {
  const [progress, setProgress] = useState<any>(null);

  const { subscribe, send, isConnected } = useWebSocket({
    onMessage: (data) => {
      if (data.book_id === bookId) {
        setProgress(data.data);
      }
    },
  });

  useEffect(() => {
    if (isConnected && bookId) {
      send({ type: 'subscribe_book', book_id: bookId });
    }
  }, [isConnected, bookId, send]);

  return { progress, isConnected };
}
