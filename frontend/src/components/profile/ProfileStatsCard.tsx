import { useNavigate } from "react-router-dom";
import { Activity, Target, Utensils, Ruler, Scale, User, Flame, HeartPulse, Salad } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import type { Profile } from "@/types/profile";
import { ACTIVITY_LABELS, GOAL_LABELS, DIET_LABELS } from "@/types/profile";

interface ProfileStatsCardProps {
  profile: Profile;
}

function bmiVariant(category: string): "success" | "warning" | "info" | "danger" {
  if (category === "Normal weight") return "success";
  if (category === "Overweight") return "warning";
  if (category === "Underweight") return "info";
  return "danger";
}

export function ProfileStatsCard({ profile }: ProfileStatsCardProps) {
  const navigate = useNavigate();

  return (
    <div className="space-y-4">
      {/* Top stats row */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-1 pt-4 px-4">
            <CardTitle className="text-xs font-medium text-muted-foreground uppercase tracking-wide">BMI</CardTitle>
            <HeartPulse className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent className="px-4 pb-4">
            <p className="text-2xl font-bold">{profile.bmi}</p>
            <Badge variant={bmiVariant(profile.bmi_category)} className="mt-1 text-xs">
              {profile.bmi_category}
            </Badge>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-1 pt-4 px-4">
            <CardTitle className="text-xs font-medium text-muted-foreground uppercase tracking-wide">Daily Calories</CardTitle>
            <Flame className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent className="px-4 pb-4">
            <p className="text-2xl font-bold">{profile.daily_calories.toLocaleString()}</p>
            <p className="text-xs text-muted-foreground mt-1">kcal / day</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-1 pt-4 px-4">
            <CardTitle className="text-xs font-medium text-muted-foreground uppercase tracking-wide">Height</CardTitle>
            <Ruler className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent className="px-4 pb-4">
            <p className="text-2xl font-bold">{profile.height_cm}</p>
            <p className="text-xs text-muted-foreground mt-1">centimetres</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between pb-1 pt-4 px-4">
            <CardTitle className="text-xs font-medium text-muted-foreground uppercase tracking-wide">Weight</CardTitle>
            <Scale className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent className="px-4 pb-4">
            <p className="text-2xl font-bold">{profile.weight_kg}</p>
            <p className="text-xs text-muted-foreground mt-1">kilograms</p>
          </CardContent>
        </Card>
      </div>

      {/* Details card */}
      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base flex items-center gap-2">
            <User className="h-4 w-4" /> Profile Details
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <Detail
              icon={<Activity className="h-4 w-4" />}
              label="Activity Level"
              value={ACTIVITY_LABELS[profile.activity_level]}
            />
            <Detail
              icon={<Target className="h-4 w-4" />}
              label="Fitness Goal"
              value={GOAL_LABELS[profile.fitness_goal]}
            />
            <Detail
              icon={<Utensils className="h-4 w-4" />}
              label="Dietary Preference"
              value={DIET_LABELS[profile.dietary_preference]}
            />
          </div>

          {profile.preferred_cuisines.length > 0 && (
            <div>
              <p className="text-xs font-medium text-muted-foreground uppercase tracking-wide mb-2">Preferred Cuisines</p>
              <div className="flex flex-wrap gap-1.5">
                {profile.preferred_cuisines.map((c) => (
                  <Badge key={c} variant="secondary">{c}</Badge>
                ))}
              </div>
            </div>
          )}

          {profile.allergies.length > 0 && (
            <div>
              <p className="text-xs font-medium text-muted-foreground uppercase tracking-wide mb-2">Allergies & Restrictions</p>
              <div className="flex flex-wrap gap-1.5">
                {profile.allergies.map((a) => (
                  <Badge key={a} variant="outline">{a}</Badge>
                ))}
              </div>
            </div>
          )}
        </CardContent>
      </Card>

      {/* Generate Diet Plan CTA */}
      <div className="flex justify-center pt-2">
        <Button
          size="lg"
          className="gap-2 px-8 shadow-md"
          onClick={() => navigate("/diet-plan")}
        >
          <Salad className="h-5 w-5" />
          Generate Diet Plan
        </Button>
      </div>
    </div>
  );
}

function Detail({ icon, label, value }: { icon: React.ReactNode; label: string; value: string }) {
  return (
    <div className="flex items-start gap-2">
      <span className="mt-0.5 text-muted-foreground">{icon}</span>
      <div>
        <p className="text-xs text-muted-foreground">{label}</p>
        <p className="text-sm font-medium">{value}</p>
      </div>
    </div>
  );
}
