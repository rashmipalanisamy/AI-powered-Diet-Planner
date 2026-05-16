export type MealType = "breakfast" | "lunch" | "dinner" | "snack";

export interface Meal {
  meal_type: MealType;
  name: string;
  description: string;
  calories: number;
  protein_g: number;
  carbs_g: number;
  fat_g: number;
  ingredients: string[];
}

export interface DayPlan {
  day_number: number;
  total_calories: number;
  meals: Meal[];
}

export interface DietPlan {
  id: string;
  user_id: string;
  target_calories: number;
  dietary_preference: string;
  fitness_goal: string;
  preferred_cuisines: string[];
  days: DayPlan[];
  generated_at: string;
}

export const MEAL_LABELS: Record<MealType, string> = {
  breakfast: "Breakfast",
  lunch: "Lunch",
  dinner: "Dinner",
  snack: "Snack",
};

export const MEAL_EMOJIS: Record<MealType, string> = {
  breakfast: "🌅",
  lunch: "☀️",
  dinner: "🌙",
  snack: "🍎",
};
