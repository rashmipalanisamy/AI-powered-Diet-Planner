import api from "./axios";
import type { Profile, CreateProfilePayload, UpdateProfilePayload } from "@/types/profile";

export const profileApi = {
  create: async (payload: CreateProfilePayload): Promise<Profile> => {
    const { data } = await api.post<Profile>("/profiles/", payload);
    return data;
  },

  getMe: async (): Promise<Profile> => {
    const { data } = await api.get<Profile>("/profiles/me");
    return data;
  },

  update: async (payload: UpdateProfilePayload): Promise<Profile> => {
    const { data } = await api.put<Profile>("/profiles/me", payload);
    return data;
  },

  delete: async (): Promise<void> => {
    await api.delete("/profiles/me");
  },
};
