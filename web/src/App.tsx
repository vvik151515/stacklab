import { Dashboard } from "./components/Dashboard";
import { Reader } from "./components/Reader";
import { Workspace } from "./components/Workspace";
import { Player } from "./components/Player";
import { IconBench, IconBook, IconHome, IconMoon, IconPath, IconSun } from "./icons";
import { usePrefs } from "./prefs";
import { linkProps, usePath } from "./router";

const FIRST = "U1";

export function App() {
  const path = usePath();
  const prefs = usePrefs();
  const parts = path.split("/").filter(Boolean);
  const area = parts[0] ?? "";
  const chapter = parts[1] ?? FIRST;

  let view: React.ReactNode;
  if (area === "olvaso") view = <Reader id={chapter} prefs={prefs} />;
  else if (area === "munkafelulet") view = <Workspace id={chapter} item={parts[2]} />;
  else if (area === "lejatszo") view = <Player id={chapter} item={parts[2]} />;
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
          T<span>.</span>
        </a>
        {dest("/", "Áttekintés", <IconHome />, area === "")}
        {dest(`/olvaso/${chapter}`, "Olvasó", <IconBook />, area === "olvaso")}
        {dest(`/munkafelulet/${chapter}`, "Munka­felület", <IconBench />, area === "munkafelulet")}
        {dest(`/lejatszo/${chapter}`, "Lejátszó", <IconPath />, area === "lejatszo")}
        <span className="spacer" />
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
