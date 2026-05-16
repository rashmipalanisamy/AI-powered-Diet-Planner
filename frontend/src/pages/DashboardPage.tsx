import { useEffect, useState } from "react";
import { Pencil, Plus, Loader2, Trash2, Salad, CalendarDays, Flame, MessageCircle } from "lucide-react";
import { ChatPanel } from "@/components/chat/ChatPanel";
import { useChatStore } from "@/store/useChatStore";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { ProfileForm } from "@/components/profile/ProfileForm";
import { ProfileStatsCard } from "@/components/profile/ProfileStatsCard";
import { useAuth } from "@/hooks/useAuth";
import { useProfileStore } from "@/store/useProfileStore";
import { toast } from "@/hooks/useToast";
import type { CreateProfilePayload } from "@/types/profile";

type View = "welcome" | "create" | "stats" | "edit";

export function DashboardPage() {
  const { user } = useAuth();
  const { profile, isLoading, hasFetched, fetchProfile, createProfile, updateProfile, deleteProfile } =
    useProfileStore();

  const [view, setView] = useState<View>("welcome");
  const { toggleOpen } = useChatStore();

  useEffect(() => {
    if (!hasFetched) fetchProfile();
  }, [hasFetched, fetchProfile]);

  // Once fetch completes, decide which view to show
  useEffect(() => {
    if (!hasFetched) return;
    setView(profile ? "stats" : "welcome");
  }, [hasFetched, profile]);

  // ── Handlers ──────────────────────────────────────────────────────────────

  const handleCreate = async (data: CreateProfilePayload) => {
    try {
      await createProfile(data);
      toast({ title: "Profile created!", description: "Your personalised plan is ready." });
      setView("stats");
    } catch {
      toast({ variant: "destructive", title: "Error", description: "Could not save your profile." });
    }
  };

  const handleUpdate = async (data: CreateProfilePayload) => {
    try {
      await updateProfile(data);
      toast({ title: "Profile updated!", description: "Changes saved successfully." });
      setView("stats");
    } catch {
      toast({ variant: "destructive", title: "Error", description: "Could not update your profile." });
    }
  };

  const handleDelete = async () => {
    if (!confirm("Delete your profile? This cannot be undone.")) return;
    try {
      await deleteProfile();
      toast({ title: "Profile deleted." });
      setView("welcome");
    } catch {
      toast({ variant: "destructive", title: "Error", description: "Could not delete your profile." });
    }
  };

  // ── Loading ────────────────────────────────────────────────────────────────

  if (!hasFetched || (isLoading && !profile)) {
    return (
      <div className="container py-16 flex items-center justify-center gap-3 text-muted-foreground">
        <Loader2 className="h-5 w-5 animate-spin" />
        <span>Loading your dashboard…</span>
      </div>
    );
  }

  // ── Render ─────────────────────────────────────────────────────────────────

  return (
    <div className="container py-8 space-y-6 max-w-4xl">

      {/* ── Header ─────────────────────────────────────────────────────────── */}
      <div className="flex items-start justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">
            {profile
              ? `Welcome back, ${user?.full_name?.split(" ")[0]}!`
              : `Hello, ${user?.full_name?.split(" ")[0]}! 👋`}
          </h1>
          <p className="text-muted-foreground mt-1">
            {profile
              ? "Here's your personalised nutrition overview."
              : "Your 30-day diet plan starts with setting up your profile."}
          </p>
        </div>

        {/* Edit / Delete — only visible on stats view */}
        {view === "stats" && profile && (
          <div className="flex gap-2 shrink-0">
            <Button variant="outline" size="sm" onClick={() => setView("edit")}>
              <Pencil className="mr-2 h-4 w-4" />
              Edit
            </Button>
            <Button
              variant="ghost"
              size="sm"
              onClick={handleDelete}
              className="text-destructive hover:text-destructive"
            >
              <Trash2 className="h-4 w-4" />
            </Button>
          </div>
        )}
      </div>

      {/* ── WELCOME — no profile, button not clicked yet ────────────────────── */}
      {view === "welcome" && (
        <div className="space-y-6">
          {/* CTA card */}
          <Card className="border-primary/20 bg-primary/5">
            <CardContent className="flex flex-col items-center text-center gap-5 py-12">
              <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-primary/10">
                <Salad className="h-9 w-9 text-primary" />
              </div>
              <div className="space-y-1">
                <h2 className="text-xl font-semibold">Ready to start your journey?</h2>
                <p className="text-muted-foreground text-sm max-w-sm">
                  Build your profile so we can calculate your BMI, daily calorie needs,
                  and create your personalised 30-day diet plan.
                </p>
              </div>
              <Button size="lg" onClick={() => setView("create")} className="gap-2">
                <Plus className="h-5 w-5" />
                Create Your Profile
              </Button>
            </CardContent>
          </Card>

          {/* Feature hint cards */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <FeatureCard icon={<Salad className="h-5 w-5 text-primary" />} title="BMI Calculator" desc="Know your Body Mass Index and what it means for your health." />
            <FeatureCard icon={<Flame className="h-5 w-5 text-primary" />} title="Calorie Target" desc="Get a personalised daily calorie goal based on your activity and goals." />
            <FeatureCard icon={<CalendarDays className="h-5 w-5 text-primary" />} title="30-Day Plan" desc="Receive a full month of tailored meal suggestions." />
          </div>
        </div>
      )}

      {/* ── CREATE — form shown after button click ───────────────────────────── */}
      {view === "create" && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Plus className="h-5 w-5 text-primary" />
              Create Your Profile
            </CardTitle>
            <CardDescription>
              Tell us about yourself so we can calculate your BMI, daily calorie needs, and build your 30-day plan.
            </CardDescription>
          </CardHeader>
          <CardContent>
            <ProfileForm
              onSubmit={handleCreate}
              onCancel={() => setView("welcome")}
              isLoading={isLoading}
              submitLabel="Create Profile"
            />
          </CardContent>
        </Card>
      )}

      {/* ── STATS — profile exists ────────────────────────────────────────────── */}
      {view === "stats" && profile && <ProfileStatsCard profile={profile} />}

      {/* ── EDIT ─────────────────────────────────────────────────────────────── */}
      {view === "edit" && profile && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Pencil className="h-5 w-5 text-primary" />
              Edit Profile
            </CardTitle>
            <CardDescription>Update your details to recalculate your calorie target and BMI.</CardDescription>
          </CardHeader>
          <CardContent>
            <ProfileForm
              defaultValues={profile}
              onSubmit={handleUpdate}
              onCancel={() => setView("stats")}
              isLoading={isLoading}
              submitLabel="Save Changes"
            />
          </CardContent>
        </Card>
      )}

      {/* ── Chat Assistant panel + FAB ────────────────────────────────────────── */}
      <ChatPanel />
      <button
        onClick={toggleOpen}
        className="fixed bottom-6 right-6 z-50 flex h-14 w-14 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-lg hover:bg-primary/90 transition-colors"
        aria-label="Open Chat Assistant"
      >
        <MessageCircle className="h-6 w-6" />
      </button>
    </div>
  );
}

function FeatureCard({ icon, title, desc }: { icon: React.ReactNode; title: string; desc: string }) {
  return (
    <Card>
      <CardContent className="flex flex-col gap-2 pt-5">
        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary/10">
          {icon}
        </div>
        <p className="font-medium text-sm">{title}</p>
        <p className="text-xs text-muted-foreground">{desc}</p>
      </CardContent>
    </Card>
  );
}
