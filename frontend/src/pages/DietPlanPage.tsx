import { useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { ArrowLeft, RefreshCw, Loader2, Salad } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { DietPlanView } from "@/components/dietplan/DietPlanView";
import { useDietPlanStore } from "@/store/useDietPlanStore";
import { toast } from "@/hooks/useToast";

export function DietPlanPage() {
  const navigate = useNavigate();
  const { plan, isLoading, isGenerating, hasFetched, fetchPlan, generatePlan } = useDietPlanStore();

  useEffect(() => {
    if (!hasFetched) fetchPlan();
  }, [hasFetched, fetchPlan]);

  const handleGenerate = async () => {
    try {
      await generatePlan();
      toast({ title: "Diet plan generated!", description: "Your 30-day personalised plan is ready." });
    } catch {
      toast({ variant: "destructive", title: "Error", description: "Could not generate plan. Make sure your profile is complete." });
    }
  };

  // ── Loading ───────────────────────────────────────────────────────────────

  if (!hasFetched || isLoading) {
    return (
      <div className="container py-16 flex items-center justify-center gap-3 text-muted-foreground">
        <Loader2 className="h-5 w-5 animate-spin" />
        <span>Loading your diet plan…</span>
      </div>
    );
  }

  // ── Generating overlay ────────────────────────────────────────────────────

  if (isGenerating) {
    return (
      <div className="container py-16 flex flex-col items-center justify-center gap-4 text-center">
        <Loader2 className="h-10 w-10 animate-spin text-primary" />
        <p className="text-lg font-semibold">Generating your personalised plan…</p>
        <p className="text-muted-foreground text-sm">We're building 30 days of meals tailored just for you.</p>
      </div>
    );
  }

  // ── Render ────────────────────────────────────────────────────────────────

  return (
    <div className="container py-8 space-y-6 max-w-4xl">
      {/* Header */}
      <div className="flex items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <Button variant="ghost" size="icon" onClick={() => navigate("/dashboard")}>
            <ArrowLeft className="h-5 w-5" />
          </Button>
          <div>
            <h1 className="text-2xl font-bold tracking-tight">Your 30-Day Diet Plan</h1>
            <p className="text-muted-foreground text-sm">Personalised meals based on your profile.</p>
          </div>
        </div>

        <Button variant="outline" size="sm" onClick={handleGenerate} disabled={isGenerating}>
          <RefreshCw className="mr-2 h-4 w-4" />
          Regenerate
        </Button>
      </div>

      {/* No plan yet */}
      {!plan && (
        <Card className="border-dashed">
          <CardContent className="flex flex-col items-center gap-4 py-16 text-center">
            <Salad className="h-12 w-12 text-primary/60" />
            <div>
              <p className="font-semibold text-lg">No plan generated yet</p>
              <p className="text-muted-foreground text-sm mt-1">Click below to generate your personalised 30-day plan.</p>
            </div>
            <Button onClick={handleGenerate} disabled={isGenerating} size="lg">
              <Salad className="mr-2 h-5 w-5" />
              Generate My Diet Plan
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Plan view */}
      {plan && <DietPlanView plan={plan} />}
    </div>
  );
}
