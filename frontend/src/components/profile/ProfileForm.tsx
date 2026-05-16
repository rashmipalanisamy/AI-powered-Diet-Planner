import { useEffect } from "react";
import { useForm, Controller } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { Loader2, AlertTriangle } from "lucide-react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { NativeSelect } from "@/components/ui/native-select";
import { TagInput } from "@/components/profile/TagInput";
import type { Profile, CreateProfilePayload } from "@/types/profile";
import { SUPPORTED_CUISINES } from "@/types/profile";

// ── BMI health notification ──────────────────────────────────────────────────

function getHealthNotification(height: number, weight: number, goal: string) {
  if (!height || !weight || height <= 0 || weight <= 0) return null;
  const bmi = weight / Math.pow(height / 100, 2);

  if (bmi < 18.5 && goal === "lose_weight") {
    return {
      type: "warning" as const,
      message: `Your BMI is ${bmi.toFixed(1)} (Underweight). Losing weight is not advisable at this level. Consider "Gain Weight" or "Maintain Weight" instead.`,
    };
  }
  if (bmi >= 25 && goal === "gain_weight") {
    const category = bmi >= 30 ? "Obese" : "Overweight";
    return {
      type: "danger" as const,
      message: `Your BMI is ${bmi.toFixed(1)} (${category}). Gaining weight is not recommended. Consider "Lose Weight" or "Maintain Weight" instead.`,
    };
  }
  return null;
}

// ── Zod schema (mirrors backend validation) ─────────────────────────────────

const profileSchema = z.object({
  name: z.string().min(2, "Name must be at least 2 characters").max(80),
  age: z.coerce.number().int().min(10, "Age must be at least 10").max(100, "Age must be 100 or younger"),
  gender: z.enum(["male", "female", "other"], { required_error: "Select a gender" }),
  height_cm: z.coerce.number({ invalid_type_error: "Enter a valid height" }).positive("Height must be positive"),
  weight_kg: z.coerce.number({ invalid_type_error: "Enter a valid weight" }).positive("Weight must be positive"),
  activity_level: z.enum(["sedentary", "lightly_active", "moderately_active", "very_active", "extra_active"], {
    required_error: "Select an activity level",
  }),
  fitness_goal: z.enum(["lose_weight", "maintain_weight", "gain_weight", "build_muscle", "improve_endurance"], {
    required_error: "Select a fitness goal",
  }),
  dietary_preference: z.enum(["omnivore", "vegetarian", "vegan", "pescatarian", "keto", "paleo", "mediterranean"], {
    required_error: "Select a dietary preference",
  }),
  preferred_cuisines: z.array(z.string()).max(10),
  allergies: z.array(z.string()).max(20),
});

type ProfileFormValues = z.infer<typeof profileSchema>;

interface ProfileFormProps {
  defaultValues?: Profile;
  onSubmit: (data: CreateProfilePayload) => Promise<void>;
  onCancel?: () => void;
  isLoading?: boolean;
  submitLabel?: string;
}

export function ProfileForm({ defaultValues, onSubmit, onCancel, isLoading, submitLabel }: ProfileFormProps) {
  const {
    register,
    handleSubmit,
    control,
    reset,
    watch,
    formState: { errors },
  } = useForm<ProfileFormValues>({
    resolver: zodResolver(profileSchema),
    defaultValues: defaultValues
      ? {
          name: defaultValues.name,
          age: defaultValues.age,
          gender: defaultValues.gender,
          height_cm: defaultValues.height_cm,
          weight_kg: defaultValues.weight_kg,
          activity_level: defaultValues.activity_level,
          fitness_goal: defaultValues.fitness_goal,
          dietary_preference: defaultValues.dietary_preference,
          preferred_cuisines: defaultValues.preferred_cuisines,
          allergies: defaultValues.allergies,
        }
      : { preferred_cuisines: [], allergies: [] },
  });

  useEffect(() => {
    if (defaultValues) reset({ ...defaultValues });
  }, [defaultValues, reset]);

  const heightCm = watch("height_cm");
  const weightKg = watch("weight_kg");
  const fitnessGoal = watch("fitness_goal");
  const healthNotification = getHealthNotification(Number(heightCm), Number(weightKg), fitnessGoal);

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-5" noValidate>
      {/* Row 1: Name + Age */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <div className="space-y-1.5">
          <Label htmlFor="name">Full Name</Label>
          <Input id="name" placeholder="Jane Doe" {...register("name")} aria-invalid={!!errors.name} />
          {errors.name && <p className="text-xs text-destructive">{errors.name.message}</p>}
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="age">Age</Label>
          <Input id="age" type="number" placeholder="28" {...register("age")} aria-invalid={!!errors.age} />
          {errors.age && <p className="text-xs text-destructive">{errors.age.message}</p>}
        </div>
      </div>

      {/* Row 2: Gender */}
      <div className="space-y-1.5">
        <Label htmlFor="gender">Gender</Label>
        <NativeSelect id="gender" {...register("gender")} aria-invalid={!!errors.gender}>
          <option value="">Select gender…</option>
          <option value="male">Male</option>
          <option value="female">Female</option>
          <option value="other">Other / Prefer not to say</option>
        </NativeSelect>
        {errors.gender && <p className="text-xs text-destructive">{errors.gender.message}</p>}
      </div>

      {/* Row 3: Height + Weight */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <div className="space-y-1.5">
          <Label htmlFor="height_cm">Height (cm)</Label>
          <Input id="height_cm" type="number" step="0.1" placeholder="165" {...register("height_cm")} aria-invalid={!!errors.height_cm} />
          {errors.height_cm && <p className="text-xs text-destructive">{errors.height_cm.message}</p>}
        </div>
        <div className="space-y-1.5">
          <Label htmlFor="weight_kg">Weight (kg)</Label>
          <Input id="weight_kg" type="number" step="0.1" placeholder="62" {...register("weight_kg")} aria-invalid={!!errors.weight_kg} />
          {errors.weight_kg && <p className="text-xs text-destructive">{errors.weight_kg.message}</p>}
        </div>
      </div>

      {/* Row 4: Activity Level */}
      <div className="space-y-1.5">
        <Label htmlFor="activity_level">Activity Level</Label>
        <NativeSelect id="activity_level" {...register("activity_level")} aria-invalid={!!errors.activity_level}>
          <option value="">Select activity level…</option>
          <option value="sedentary">Sedentary (little or no exercise)</option>
          <option value="lightly_active">Lightly Active (1–3 days/week)</option>
          <option value="moderately_active">Moderately Active (3–5 days/week)</option>
          <option value="very_active">Very Active (6–7 days/week)</option>
          <option value="extra_active">Extra Active (physical job + training)</option>
        </NativeSelect>
        {errors.activity_level && <p className="text-xs text-destructive">{errors.activity_level.message}</p>}
      </div>

      {/* Row 5: Fitness Goal */}
      <div className="space-y-1.5">
        <Label htmlFor="fitness_goal">Fitness Goal</Label>
        <NativeSelect id="fitness_goal" {...register("fitness_goal")} aria-invalid={!!errors.fitness_goal}>
          <option value="">Select fitness goal…</option>
          <option value="lose_weight">Lose Weight</option>
          <option value="maintain_weight">Maintain Weight</option>
          <option value="gain_weight">Gain Weight</option>
          <option value="build_muscle">Build Muscle</option>
          <option value="improve_endurance">Improve Endurance</option>
        </NativeSelect>
        {errors.fitness_goal && <p className="text-xs text-destructive">{errors.fitness_goal.message}</p>}
      </div>

      {/* Health notification — shown when BMI conflicts with selected goal */}
      {healthNotification && (
        <div className={[
          "flex gap-2.5 rounded-lg border px-4 py-3 text-sm",
          healthNotification.type === "danger"
            ? "border-destructive/40 bg-destructive/10 text-destructive"
            : "border-amber-400/40 bg-amber-50 text-amber-800 dark:bg-amber-950 dark:text-amber-200",
        ].join(" ")}>
          <AlertTriangle className="h-4 w-4 shrink-0 mt-0.5" />
          <p>{healthNotification.message}</p>
        </div>
      )}

      {/* Row 6: Dietary Preference */}
      <div className="space-y-1.5">
        <Label htmlFor="dietary_preference">Dietary Preference</Label>
        <NativeSelect id="dietary_preference" {...register("dietary_preference")} aria-invalid={!!errors.dietary_preference}>
          <option value="">Select dietary preference…</option>
          <option value="omnivore">Omnivore</option>
          <option value="vegetarian">Vegetarian</option>
          <option value="vegan">Vegan</option>
          <option value="pescatarian">Pescatarian</option>
          <option value="keto">Keto</option>
          <option value="paleo">Paleo</option>
          <option value="mediterranean">Mediterranean</option>
        </NativeSelect>
        {errors.dietary_preference && <p className="text-xs text-destructive">{errors.dietary_preference.message}</p>}
      </div>

      {/* Row 7: Preferred Cuisines */}
      <div className="space-y-1.5">
        <Label>Preferred Cuisines <span className="text-muted-foreground text-xs">(select all that apply)</span></Label>
        <Controller
          name="preferred_cuisines"
          control={control}
          render={({ field }) => (
            <div className="flex flex-wrap gap-2">
              {SUPPORTED_CUISINES.map((cuisine) => {
                const selected = field.value.includes(cuisine);
                return (
                  <button
                    key={cuisine}
                    type="button"
                    onClick={() =>
                      field.onChange(
                        selected
                          ? field.value.filter((c: string) => c !== cuisine)
                          : [...field.value, cuisine]
                      )
                    }
                    className={[
                      "rounded-full px-4 py-1.5 text-sm font-medium border transition-colors",
                      selected
                        ? "bg-primary text-primary-foreground border-primary"
                        : "bg-background text-foreground border-border hover:bg-muted",
                    ].join(" ")}
                  >
                    {cuisine}
                  </button>
                );
              })}
            </div>
          )}
        />
      </div>

      {/* Row 8: Allergies */}
      <div className="space-y-1.5">
        <Label>Allergies / Restrictions <span className="text-muted-foreground text-xs">(up to 20)</span></Label>
        <Controller
          name="allergies"
          control={control}
          render={({ field }) => (
            <TagInput
              value={field.value}
              onChange={field.onChange}
              placeholder="e.g. peanuts, gluten…"
              maxTags={20}
            />
          )}
        />
      </div>

      {/* Actions */}
      <div className="flex gap-3 pt-2">
        <Button type="submit" disabled={isLoading} className="flex-1 sm:flex-none sm:min-w-[140px]">
          {isLoading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
          {isLoading ? "Saving…" : (submitLabel ?? "Save Profile")}
        </Button>
        {onCancel && (
          <Button type="button" variant="outline" onClick={onCancel} disabled={isLoading}>
            Cancel
          </Button>
        )}
      </div>
    </form>
  );
}
