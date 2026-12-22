import { createContext, useContext } from "react";
import { api, setProfile } from "./api";
import type { ProfileInfo } from "./types";

// The choice is asked for once per start of the program: the session token is new at every start.
const KEY = "stacklab.profile";

export function rememberedProfile(): string | null {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) ?? "null") as { id: string; session: string } | null;
    return saved && saved.session === api.token ? saved.id : null;
  } catch {
    return null;
  }
}

export function chooseProfile(id: string | null) {
  setProfile(id ?? "");
  if (id) localStorage.setItem(KEY, JSON.stringify({ id, session: api.token }));
  else localStorage.removeItem(KEY);
}

export interface ProfileCtx { profile: ProfileInfo; leave: () => void; refresh: () => void }
export const ProfileContext = createContext<ProfileCtx | null>(null);
export function useProfile(): ProfileCtx {
  const c = useContext(ProfileContext);
  if (!c) throw new Error("no profile");
  return c;
}

/** "ma", "tegnap", "5 napja", then the date. */
export function ago(iso: string): string {
  const day = (d: Date) => new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
  const days = Math.round((day(new Date()) - day(new Date(iso))) / 86_400_000);
  if (days <= 0) return "ma";
  if (days === 1) return "tegnap";
  if (days < 30) return `${days} napja`;
  return new Date(iso).toLocaleDateString("hu-HU", { year: "numeric", month: "long", day: "numeric" });
}
