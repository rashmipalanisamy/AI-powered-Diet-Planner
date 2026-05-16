import api from "@/api/axios";
import type { ChatMessage } from "@/types/chat";

export const chatApi = {
  sendMessage: async (message: string): Promise<{ response: string }> => {
    const res = await api.post<{ response: string }>("/chat/message", { message });
    return res.data;
  },

  getHistory: async (): Promise<ChatMessage[]> => {
    const res = await api.get<ChatMessage[]>("/chat/history");
    return res.data;
  },

  clearHistory: async (): Promise<void> => {
    await api.delete("/chat/history");
  },
};
