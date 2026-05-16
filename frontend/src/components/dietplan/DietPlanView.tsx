import { useState } from "react";
import { ChevronDown, ChevronUp, Flame, Beef, Wheat, Droplets } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import type { DietPlan, DayPlan, Meal, MealType } from "@/types/dietPlan";
import { MEAL_LABELS, MEAL_EMOJIS } from "@/types/dietPlan";
import { cn } from "@/lib/utils";

// ── Meal card ────────────────────────────────────────────────────────────────

function MealCard({ meal }: { meal: Meal }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="rounded-lg border bg-card overflow-hidden">
      <button
        className="w-full flex items-center justify-between gap-3 p-3 text-left hover:bg-muted/40 transition-colors"
        onClick={() => setOpen((v) => !v)}
      >
        <div className="flex items-center gap-2 min-w-0">
          <span className="text-lg shrink-0">{MEAL_EMOJIS[meal.meal_type as MealType]}</span>
          <div className="min-w-0">
            <p className="text-xs font-medium text-muted-foreground uppercase tracking-wide">
              {MEAL_LABELS[meal.meal_type as MealType]}
            </p>
            <p className="text-sm font-semibold truncate">{meal.name}</p>
          </div>
        </div>
        <div className="flex items-center gap-3 shrink-0">
          <span className="text-sm font-medium text-primary">{meal.calories} kcal</span>
          {open ? <ChevronUp className="h-4 w-4 text-muted-foreground" /> : <ChevronDown className="h-4 w-4 text-muted-foreground" />}
        </div>
      </button>

      {open && (
        <div className="border-t px-3 pb-3 pt-2 space-y-3">
          <p className="text-xs text-muted-foreground">{meal.description}</p>

          {/* Macros */}
          <div className="grid grid-cols-3 gap-2">
            <MacroChip icon={<Beef className="h-3 w-3" />} label="Protein" value={`${meal.protein_g}g`} color="text-blue-600" />
            <MacroChip icon={<Wheat className="h-3 w-3" />} label="Carbs" value={`${meal.carbs_g}g`} color="text-amber-600" />
            <MacroChip icon={<Droplets className="h-3 w-3" />} label="Fat" value={`${meal.fat_g}g`} color="text-rose-600" />
          </div>

          {/* Ingredients */}
          <div>
            <p className="text-xs font-medium text-muted-foreground mb-1.5">Ingredients</p>
            <div className="flex flex-wrap gap-1">
              {meal.ingredients.map((ing) => (
                <Badge key={ing} variant="secondary" className="text-xs">{ing}</Badge>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function MacroChip({ icon, label, value, color }: { icon: React.ReactNode; label: string; value: string; color: string }) {
  return (
    <div className="rounded-md bg-muted px-2 py-1.5 text-center">
      <div className={cn("flex items-center justify-center gap-1 mb-0.5", color)}>{icon}<span className="text-xs font-medium">{value}</span></div>
      <p className="text-xs text-muted-foreground">{label}</p>
    </div>
  );
}

// ── Day card ─────────────────────────────────────────────────────────────────

function DayCard({ day, isSelected, onClick }: { day: DayPlan; isSelected: boolean; onClick: () => void }) {
  return (
    <button
      onClick={onClick}
      className={cn(
        "shrink-0 flex flex-col items-center rounded-xl px-3 py-2 border text-sm font-medium transition-colors",
        isSelected
          ? "bg-primary text-primary-foreground border-primary"
          : "bg-card text-foreground border-border hover:bg-muted"
      )}
    >
      <span className="text-xs opacity-70">Day</span>
      <span className="text-lg font-bold leading-none">{day.day_number}</span>
      <span className={cn("text-xs mt-0.5", isSelected ? "opacity-80" : "text-muted-foreground")}>
        {day.total_calories} kcal
      </span>
    </button>
  );
}

// ── Week tab ─────────────────────────────────────────────────────────────────

function WeekTab({ week, isActive, onClick }: { week: number; isActive: boolean; onClick: () => void }) {
  return (
    <button
      onClick={onClick}
      className={cn(
        "px-4 py-1.5 rounded-full text-sm font-medium transition-colors",
        isActive ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:text-foreground hover:bg-muted"
      )}
    >
      Week {week}
    </button>
  );
}

// ── Main view ─────────────────────────────────────────────────────────────────

interface DietPlanViewProps {
  plan: DietPlan;
}

export function DietPlanView({ plan }: DietPlanViewProps) {
  const [activeWeek, setActiveWeek] = useState(1);
  const [selectedDay, setSelectedDay] = useState(1);

  const weekDays = plan.days.slice((activeWeek - 1) * 7, activeWeek * 7);
  const currentDay = plan.days.find((d) => d.day_number === selectedDay) ?? plan.days[0];

  const handleWeekChange = (week: number) => {
    setActiveWeek(week);
    setSelectedDay((week - 1) * 7 + 1);
  };

  return (
    <div className="space-y-4">
      {/* Summary banner */}
      <Card className="bg-primary/5 border-primary/20">
        <CardContent className="flex flex-wrap items-center gap-4 py-3 px-4">
          <div className="flex items-center gap-2">
            <Flame className="h-4 w-4 text-primary" />
            <span className="text-sm font-medium">{plan.target_calories.toLocaleString()} kcal / day target</span>
          </div>
          <Badge variant="secondary" className="capitalize">{plan.dietary_preference.replace(/_/g, " ")}</Badge>
          <Badge variant="outline" className="capitalize">{plan.fitness_goal.replace(/_/g, " ")}</Badge>
          {plan.preferred_cuisines.map((c) => (
            <Badge key={c} variant="secondary" className="bg-primary/10 text-primary border-primary/20">{c}</Badge>
          ))}
          <span className="ml-auto text-xs text-muted-foreground">
            Generated {new Date(plan.generated_at).toLocaleDateString()}
          </span>
        </CardContent>
      </Card>

      {/* Week tabs */}
      <div className="flex gap-1 bg-muted/40 rounded-full p-1 w-fit">
        {[1, 2, 3, 4].map((w) => (
          <WeekTab key={w} week={w} isActive={activeWeek === w} onClick={() => handleWeekChange(w)} />
        ))}
      </div>

      {/* Day selector */}
      <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-none">
        {weekDays.map((day) => (
          <DayCard
            key={day.day_number}
            day={day}
            isSelected={selectedDay === day.day_number}
            onClick={() => setSelectedDay(day.day_number)}
          />
        ))}
      </div>

      {/* Meals for selected day */}
      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base flex items-center justify-between">
            <span>Day {currentDay.day_number} — Meal Plan</span>
            <span className="text-sm font-normal text-muted-foreground">{currentDay.total_calories} kcal total</span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-2">
          {currentDay.meals.map((meal) => (
            <MealCard key={meal.meal_type} meal={meal} />
          ))}
        </CardContent>
      </Card>
    </div>
  );
}
