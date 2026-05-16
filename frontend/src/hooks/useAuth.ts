import { useAuthStore } from "@/store/useAuthStore";

export function useAuth() {
  const { user, token, isAuthenticated, isLoading, error, login, signup, logout, clearError } =
    useAuthStore();

  return { user, token, isAuthenticated, isLoading, error, login, signup, logout, clearError };
}
