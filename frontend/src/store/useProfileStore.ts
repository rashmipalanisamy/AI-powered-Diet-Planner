import { create } from "zustand";
import type { Profile, CreateProfilePayload, UpdateProfilePayload } from "@/types/profile";
import { profileApi } from "@/api/profile";

interface ProfileState {
  profile: Profile | null;
  isLoading: boolean;
  error: string | null;
  hasFetched: boolean;
}

interface ProfileActions {
  fetchProfile: () => Promise<void>;
  createProfile: (payload: CreateProfilePayload) => Promise<void>;
  updateProfile: (payload: UpdateProfilePayload) => Promise<void>;
  deleteProfile: () => Promise<void>;
  clearProfile: () => void;
}

export const useProfileStore = create<ProfileState & ProfileActions>((set) => ({
  profile: null,
  isLoading: false,
  error: null,
  hasFetched: false,

  fetchProfile: async () => {
    set({ isLoading: true, error: null });
    try {
      const profile = await profileApi.getMe();
      set({ profile, isLoading: false, hasFetched: true });
    } catch (err: unknown) {
      const is404 = (err as { response?: { status?: number } })?.response?.status === 404;
      set({ profile: null, isLoading: false, hasFetched: true, error: is404 ? null : "Failed to load profile" });
    }
  },

  createProfile: async (payload) => {
    set({ isLoading: true, error: null });
    try {
      const profile = await profileApi.create(payload);
      set({ profile, isLoading: false });
    } catch (err: unknown) {
      const msg = extractMessage(err);
      set({ isLoading: false, error: msg });
      throw err;
    }
  },

  updateProfile: async (payload) => {
    set({ isLoading: true, error: null });
    try {
      const profile = await profileApi.update(payload);
      set({ profile, isLoading: false });
    } catch (err: unknown) {
      const msg = extractMessage(err);
      set({ isLoading: false, error: msg });
      throw err;
    }
  },

  deleteProfile: async () => {
    set({ isLoading: true, error: null });
    try {
      await profileApi.delete();
      set({ profile: null, isLoading: false, hasFetched: false });
    } catch (err: unknown) {
      const msg = extractMessage(err);
      set({ isLoading: false, error: msg });
      throw err;
    }
  },

  clearProfile: () => set({ profile: null, hasFetched: false, error: null }),
}));

function extractMessage(err: unknown): string {
  if (err && typeof err === "object" && "response" in err) {
    const detail = (err as { response?: { data?: { detail?: unknown } } })?.response?.data?.detail;
    if (typeof detail === "string") return detail;
    if (Array.isArray(detail)) return detail.map((d) => d.msg).join(", ");
  }
  return "An unexpected error occurred";
}
