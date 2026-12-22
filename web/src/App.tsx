import { useCallback, useEffect, useMemo, useState } from "react";
import { api } from "./api";
import { Dashboard } from "./components/Dashboard";
import { Reader } from "./components/Reader";
import { Workspace } from "./components/Workspace";
import { Player } from "./components/Player";
import { ProfilePage } from "./components/ProfilePage";
import { Review } from "./components/Review";
import { SituationPage, Situations } from "./components/Situations";
import { Welcome } from "./components/Welcome";
import { IconBench, IconBook, IconHome, IconMoon, IconPath, IconPuzzle, IconRepeat, IconSun, IconUser, Mark } from "./icons";
import { usePrefs } from "./prefs";
import { ProfileContext, chooseProfile, rememberedProfile } from "./profile";
import { linkProps, navigate, usePath } from "./router";
import type { ProfileInfo, ProfileList } from "./types";

/** Asks who is learning, then shows the program for that learner. */
export function App() {
  const prefs = usePrefs();
  const [data, setData] = useState<ProfileList | null>(null);
  const [pid, setPid] = useState<string | null>(null);
  const [error, setError] = useState("");
  const load = useCallback(async () => setData(await api.profiles()), []);

  useEffect(() => {
    load()
      .then(() => { const id = rememberedProfile(); if (id) { chooseProfile(id); setPid(id); } })
      .catch((e) => setError(String(e.message ?? e)));
    const again = () => { chooseProfile(null); setPid(null); void load(); };
    window.addEventListener("profile-needed", again);
    return () => window.removeEventListener("profile-needed", again);
  }, [load]);

  const profile = data?.profiles.find((p) => p.id === pid);
  const ctx = useMemo(
    () => profile && { profile, refresh: () => void load(), leave: () => { chooseProfile(null); setPid(null); navigate("/"); void load(); } },
    [profile, load],
  );
  if (error) return <div className="error-box">A program nem érhető el: {error}. Indítsd újra a StackLabot, és töltsd be újra az oldalt.</div>;
  if (!data) return <div className="loading">Betöltés…</div>;
  if (!ctx) return <Welcome data={data} reload={load} onChoose={(p) => { chooseProfile(p.id); setPid(p.id); }} />;
  return (
    <ProfileContext.Provider value={ctx}>
      <Shell key={ctx.profile.id} profile={ctx.profile} first={data.first_chapter ?? "P1"} prefs={prefs} />
    </ProfileContext.Provider>
  );
}

function Shell({ profile, first, prefs }: { profile: ProfileInfo; first: string; prefs: ReturnType<typeof usePrefs> }) {
  const path = usePath();
  const parts = path.split("/").filter(Boolean);
  const area = parts[0] ?? "";
  // the rail opens the chapter seen last: in this visit, or before it
  const [seen, setSeen] = useState(profile.last_chapter?.id ?? first);
  const reading = area === "helyzetek" ? undefined : parts[1];
  const chapter = reading ?? seen;
  useEffect(() => { if (reading) setSeen(reading); }, [reading]);

  let view: React.ReactNode;
  if (area === "olvaso") view = <Reader id={chapter} prefs={prefs} />;
  else if (area === "munkafelulet") view = <Workspace id={chapter} item={parts[2]} />;
  else if (area === "lejatszo") view = <Player id={chapter} item={parts[2]} />;
  else if (area === "helyzetek") view = parts[1] && parts[2] ? <SituationPage key={path} sid={parts[1]} seed={parts[2]} /> : <Situations />;
  else if (area === "ismetles") view = <Review />;
  else if (area === "profil") view = <ProfilePage />;
  else view = <Dashboard />;

  const dest = (to: string, label: string, icon: React.ReactNode, current: boolean) => (
    <a className="dest" {...linkProps(to)} aria-current={current ? "page" : undefined}>
      {icon}
      <span>{label}</span>
    </a>
  );

  return (
    <div className="shell">
      <nav className="rail" aria-label="Fő navigáció">
        <a className="rail-mark" {...linkProps("/")} aria-label="StackLab – áttekintés">
          <Mark />
        </a>
        {dest("/", "Áttekintés", <IconHome />, area === "")}
        {dest(`/olvaso/${chapter}`, "Olvasó", <IconBook />, area === "olvaso")}
        {dest(`/munkafelulet/${chapter}`, "Munka­felület", <IconBench />, area === "munkafelulet")}
        {dest("/helyzetek", "Új helyzetek", <IconPuzzle />, area === "helyzetek")}
        {dest("/ismetles", "Ismétlés", <IconRepeat />, area === "ismetles")}
        {dest(`/lejatszo/${chapter}`, "Lejátszó", <IconPath />, area === "lejatszo")}
        <span className="spacer" />
        {dest("/profil", profile.name, <IconUser />, area === "profil")}
        <button
          className="dest"
          onClick={() => prefs.setTheme(prefs.theme === "dark" ? "light" : "dark")}
          aria-label={prefs.theme === "dark" ? "Világos téma" : "Sötét téma"}
        >
          {prefs.theme === "dark" ? <IconSun /> : <IconMoon />}
          <span>{prefs.theme === "dark" ? "Világos" : "Sötét"}</span>
        </button>
      </nav>
      <main className="view">{view}</main>
    </div>
  );
}
