import api from "./axios";
import type { DietPlan } from "@/types/dietPlan";

export const dietPlanApi = {
  generate: async (): Promise<DietPlan> => {
    const { data } = await api.post<DietPlan>("/diet-plan/generate");
    return data;
  },

  getMe: async (): Promise<DietPlan> => {
    const { data } = await api.get<DietPlan>("/diet-plan/me");
    return data;
  },

  delete: async (): Promise<void> => {
    await api.delete("/diet-plan/me");
  },
};
