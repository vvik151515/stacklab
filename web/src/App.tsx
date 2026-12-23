import { useCallback, useEffect, useMemo, useState } from "react";
import { api } from "./api";
import { Dashboard } from "./components/Dashboard";
import { Palette, type Command } from "./components/Palette";
import { Welcome } from "./components/Welcome";
import { IconBench, IconBook, IconHome, IconMoon, IconNote, IconPath, IconPuzzle, IconRepeat, IconSearch, IconSun, IconUser, Mark } from "./icons";
import { Boundary, later } from "./later";
import { usePrefs } from "./prefs";
import { ProfileContext, chooseProfile, rememberedProfile } from "./profile";
import { linkProps, navigate, usePath } from "./router";
import type { ProfileInfo, ProfileList } from "./types";

// Each page is fetched when it is first opened; the overview is the one everybody starts with.
const Reader = later(() => import("./components/Reader").then((m) => m.Reader));
const Workspace = later(() => import("./components/Workspace").then((m) => m.Workspace));
const Player = later(() => import("./components/Player").then((m) => m.Player));
const Situations = later(() => import("./components/Situations").then((m) => m.Situations));
const SituationPage = later(() => import("./components/Situations").then((m) => m.SituationPage));
const Challenges = later(() => import("./components/Challenges").then((m) => m.Challenges));
const ChallengePage = later(() => import("./components/Challenges").then((m) => m.ChallengePage));
const Review = later(() => import("./components/Review").then((m) => m.Review));
const Mistakes = later(() => import("./components/Mistakes").then((m) => m.Mistakes));
const NotesPage = later(() => import("./components/Notes").then((m) => m.NotesPage));
const ProfilePage = later(() => import("./components/ProfilePage").then((m) => m.ProfilePage));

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
  const reading = area === "helyzetek" || area === "osszetett" ? undefined : parts[1];
  const chapter = reading ?? seen;
  useEffect(() => { if (reading) setSeen(reading); }, [reading]);

  const [searching, setSearching] = useState(false);
  const [local, setLocal] = useState<Command[]>([]); // what the open chapter can jump to
  const commands = useMemo<Command[]>(() => {
    const go = (id: string, label: string, to: string) => ({ id, group: "Oldal", label, run: () => { navigate(to); window.scrollTo(0, 0); } });
    const dark = prefs.theme === "dark";
    return [
      ...local,
      go("p-home", "Áttekintés", "/"),
      go("p-bench", "Munkafelület", `/munkafelulet/${chapter}`),
      go("p-new", "Új helyzetek", "/helyzetek"),
      go("p-challenges", "Összetett feladatok", "/osszetett"),
      go("p-review", "Ismétlés", "/ismetles"),
      go("p-mistakes", "Hibáim", "/hibaim"),
      go("p-notes", "Jegyzetek", "/jegyzetek"),
      go("p-profile", "Profil", "/profil"),
      { id: "theme", group: "Nézet", label: dark ? "Világos téma" : "Sötét téma", run: () => prefs.setTheme(dark ? "light" : "dark") },
    ];
  }, [local, chapter, prefs]);

  let view: React.ReactNode;
  if (area === "olvaso") view = <Reader key={chapter} id={chapter} prefs={prefs} setCommands={setLocal} />;
  else if (area === "munkafelulet") view = <Workspace id={chapter} item={parts[2]} />;
  else if (area === "lejatszo") view = <Player id={chapter} item={parts[2]} />;
  else if (area === "helyzetek") view = parts[1] && parts[2] ? <SituationPage key={path} sid={parts[1]} seed={parts[2]} /> : <Situations />;
  else if (area === "osszetett") view = parts[1] && parts[2] ? <ChallengePage key={path} cid={parts[1]} seed={parts[2]} /> : <Challenges />;
  else if (area === "ismetles") view = <Review />;
  else if (area === "hibaim") view = <Mistakes />;
  else if (area === "jegyzetek") view = <NotesPage />;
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
        <a className="rail-mark" href="/" onClick={linkProps("/").onClick} aria-label="StackLab – áttekintés">
          <Mark />
        </a>
        {dest("/", "Áttekintés", <IconHome />, area === "")}
        <button className="dest" onClick={() => setSearching(true)} title="Ctrl+K">
          <IconSearch />
          <span>Keresés</span>
        </button>
        {dest(`/olvaso/${chapter}`, "Olvasó", <IconBook />, area === "olvaso")}
        {dest(`/munkafelulet/${chapter}`, "Munka­felület", <IconBench />, area === "munkafelulet")}
        {dest("/helyzetek", "Új helyzetek", <IconPuzzle />, area === "helyzetek" || area === "osszetett")}
        {dest("/ismetles", "Ismétlés", <IconRepeat />, area === "ismetles" || area === "hibaim")}
        {dest(`/lejatszo/${chapter}`, "Lejátszó", <IconPath />, area === "lejatszo")}
        {dest("/jegyzetek", "Jegyzetek", <IconNote />, area === "jegyzetek")}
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
      <main className="view"><Boundary key={path}>{view}</Boundary></main>
      <Palette open={searching} setOpen={setSearching} commands={commands} />
    </div>
  );
}
