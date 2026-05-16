export type Gender = "male" | "female" | "other";

export type ActivityLevel =
  | "sedentary"
  | "lightly_active"
  | "moderately_active"
  | "very_active"
  | "extra_active";

export type FitnessGoal =
  | "lose_weight"
  | "maintain_weight"
  | "gain_weight"
  | "build_muscle"
  | "improve_endurance";

export type DietaryPreference =
  | "omnivore"
  | "vegetarian"
  | "vegan"
  | "pescatarian"
  | "keto"
  | "paleo"
  | "mediterranean";

export interface Profile {
  id: string;
  user_id: string;
  name: string;
  age: number;
  gender: Gender;
  height_cm: number;
  weight_kg: number;
  activity_level: ActivityLevel;
  fitness_goal: FitnessGoal;
  dietary_preference: DietaryPreference;
  preferred_cuisines: string[];
  allergies: string[];
  bmi: number;
  bmi_category: string;
  daily_calories: number;
  created_at: string;
  updated_at: string;
}

export interface CreateProfilePayload {
  name: string;
  age: number;
  gender: Gender;
  height_cm: number;
  weight_kg: number;
  activity_level: ActivityLevel;
  fitness_goal: FitnessGoal;
  dietary_preference: DietaryPreference;
  preferred_cuisines: string[];
  allergies: string[];
}

export type UpdateProfilePayload = Partial<CreateProfilePayload>;

// ── Cuisine options (mirrors backend SUPPORTED_CUISINES) ────────────────────

export const SUPPORTED_CUISINES = [
  "International",
  "Indian",
  "Mediterranean",
  "Italian",
  "Asian",
  "American",
  "Mexican",
] as const;

// ── Display label maps ──────────────────────────────────────────────────────

export const ACTIVITY_LABELS: Record<ActivityLevel, string> = {
  sedentary: "Sedentary",
  lightly_active: "Lightly Active",
  moderately_active: "Moderately Active",
  very_active: "Very Active",
  extra_active: "Extra Active",
};

export const GOAL_LABELS: Record<FitnessGoal, string> = {
  lose_weight: "Lose Weight",
  maintain_weight: "Maintain Weight",
  gain_weight: "Gain Weight",
  build_muscle: "Build Muscle",
  improve_endurance: "Improve Endurance",
};

export const DIET_LABELS: Record<DietaryPreference, string> = {
  omnivore: "Omnivore",
  vegetarian: "Vegetarian",
  vegan: "Vegan",
  pescatarian: "Pescatarian",
  keto: "Keto",
  paleo: "Paleo",
  mediterranean: "Mediterranean",
};
