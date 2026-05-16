import { create } from "zustand";
import type { DietPlan } from "@/types/dietPlan";
import { dietPlanApi } from "@/api/dietPlan";

interface DietPlanState {
  plan: DietPlan | null;
  isLoading: boolean;
  isGenerating: boolean;
  error: string | null;
  hasFetched: boolean;
}

interface DietPlanActions {
  fetchPlan: () => Promise<void>;
  generatePlan: () => Promise<void>;
  deletePlan: () => Promise<void>;
  clearPlan: () => void;
}

export const useDietPlanStore = create<DietPlanState & DietPlanActions>((set) => ({
  plan: null,
  isLoading: false,
  isGenerating: false,
  error: null,
  hasFetched: false,

  fetchPlan: async () => {
    set({ isLoading: true, error: null });
    try {
      const plan = await dietPlanApi.getMe();
      set({ plan, isLoading: false, hasFetched: true });
    } catch (err: unknown) {
      const is404 = (err as { response?: { status?: number } })?.response?.status === 404;
      set({ plan: null, isLoading: false, hasFetched: true, error: is404 ? null : "Failed to load plan" });
    }
  },

  generatePlan: async () => {
    set({ isGenerating: true, error: null });
    try {
      const plan = await dietPlanApi.generate();
      set({ plan, isGenerating: false, hasFetched: true });
    } catch (err: unknown) {
      const msg = extract(err);
      set({ isGenerating: false, error: msg });
      throw err;
    }
  },

  deletePlan: async () => {
    set({ isLoading: true, error: null });
    try {
      await dietPlanApi.delete();
      set({ plan: null, isLoading: false, hasFetched: false });
    } catch (err: unknown) {
      set({ isLoading: false, error: extract(err) });
      throw err;
    }
  },

  clearPlan: () => set({ plan: null, hasFetched: false, error: null }),
}));

function extract(err: unknown): string {
  const detail = (err as { response?: { data?: { detail?: unknown } } })?.response?.data?.detail;
  if (typeof detail === "string") return detail;
  return "An unexpected error occurred";
}
