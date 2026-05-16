import { create } from "zustand";
import { persist, createJSONStorage } from "zustand/middleware";
import type { User, LoginPayload, SignupPayload } from "@/types/auth";
import { authApi } from "@/api/auth";

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}

interface AuthActions {
  login: (payload: LoginPayload) => Promise<void>;
  signup: (payload: SignupPayload) => Promise<void>;
  logout: () => void;
  clearError: () => void;
  refreshUser: () => Promise<void>;
}

export const useAuthStore = create<AuthState & AuthActions>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      isLoading: false,
      error: null,

      login: async (payload) => {
        set({ isLoading: true, error: null });
        try {
          const { user, token } = await authApi.login(payload);
          set({ user, token: token.access_token, isAuthenticated: true, isLoading: false });
        } catch (err: unknown) {
          const message = extractErrorMessage(err);
          set({ isLoading: false, error: message });
          throw err;
        }
      },

      signup: async (payload) => {
        set({ isLoading: true, error: null });
        try {
          const { user, token } = await authApi.signup(payload);
          set({ user, token: token.access_token, isAuthenticated: true, isLoading: false });
        } catch (err: unknown) {
          const message = extractErrorMessage(err);
          set({ isLoading: false, error: message });
          throw err;
        }
      },

      logout: () => {
        set({ user: null, token: null, isAuthenticated: false, error: null });
      },

      clearError: () => set({ error: null }),

      refreshUser: async () => {
        if (!get().token) return;
        try {
          const user = await authApi.getMe();
          set({ user });
        } catch {
          get().logout();
        }
      },
    }),
    {
      name: "dietplanner-auth",
      storage: createJSONStorage(() => localStorage),
      partialize: (state) => ({ user: state.user, token: state.token, isAuthenticated: state.isAuthenticated }),
    }
  )
);

function extractErrorMessage(err: unknown): string {
  if (err && typeof err === "object" && "response" in err) {
    const response = (err as { response?: { data?: { detail?: unknown } } }).response;
    const detail = response?.data?.detail;
    if (typeof detail === "string") return detail;
    if (Array.isArray(detail)) return detail.map((d) => d.msg).join(", ");
  }
  return "An unexpected error occurred";
}
