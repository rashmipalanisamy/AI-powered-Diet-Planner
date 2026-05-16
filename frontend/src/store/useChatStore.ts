import { create } from "zustand";
import type { ChatMessage } from "@/types/chat";
import { chatApi } from "@/api/chat";

interface ChatState {
  messages: ChatMessage[];
  isLoading: boolean;
  isOpen: boolean;
  hasFetched: boolean;
  error: string | null;
}

interface ChatActions {
  toggleOpen: () => void;
  sendMessage: (text: string) => Promise<void>;
  loadHistory: () => Promise<void>;
  clearHistory: () => Promise<void>;
}

export const useChatStore = create<ChatState & ChatActions>((set, get) => ({
  messages: [],
  isLoading: false,
  isOpen: false,
  hasFetched: false,
  error: null,

  toggleOpen: () => {
    const { isOpen, hasFetched, loadHistory } = get();
    const opening = !isOpen;
    set({ isOpen: opening, error: null });
    if (opening && !hasFetched) {
      loadHistory();
    }
  },

  loadHistory: async () => {
    try {
      const messages = await chatApi.getHistory();
      set({ messages, hasFetched: true });
    } catch {
      set({ hasFetched: true });
    }
  },

  sendMessage: async (text: string) => {
    const userMsg: ChatMessage = { role: "user", content: text };
    set((state) => ({
      messages: [...state.messages, userMsg],
      isLoading: true,
      error: null,
    }));
    try {
      const { response } = await chatApi.sendMessage(text);
      const assistantMsg: ChatMessage = { role: "assistant", content: response };
      set((state) => ({
        messages: [...state.messages, assistantMsg],
        isLoading: false,
      }));
    } catch {
      set({
        isLoading: false,
        error: "Failed to get a response. Please try again.",
      });
    }
  },

  clearHistory: async () => {
    try {
      await chatApi.clearHistory();
      set({ messages: [] });
    } catch {
      // best-effort clear
    }
  },
}));
