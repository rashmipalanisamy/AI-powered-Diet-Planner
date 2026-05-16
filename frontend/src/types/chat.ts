export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
  created_at?: string;
}
