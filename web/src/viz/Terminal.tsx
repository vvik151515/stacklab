import { useEffect, useRef, useState } from "react";
import { api } from "../api";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

interface Tree { dirs: string[]; files: Record<string, string>; cwd: string }
interface Result extends Tree {
  source: { kind: string; label: string };
  output: string;
  who: string;
  steps: { part: string; at: string }[];
  ran: string | null;
}
interface Entry { line: string; from: string; r: Result }
interface Goal { text: string; cwd?: string; ran?: string; has?: string; who?: string; says?: string }

const WHO: Record<string, string> = {
  terminal: "a terminál válaszol",
  python: "a Python válaszol; a programod nem indult el",
  program: "a programod válaszol",
  code: "a Python válaszol: a programod szövegében talált hibát",
};
const last = (path: string) => path.split("/").at(-1);
const win = (path: string) => `…\\${path.replaceAll("/", "\\")}`;

function Folder({ at, tree }: { at: string; tree: Tree }) {
  const inside = (p: string) => p.startsWith(`${at}/`) && !p.slice(at.length + 1).includes("/");
  const files = Object.keys(tree.files).filter(inside);
  const dirs = tree.dirs.filter(inside);
  return (
    <li className={at === tree.cwd ? "here" : ""}>
      <span className="tm-dir">{last(at)}{at === tree.cwd && <b>itt állsz</b>}</span>
      {files.length + dirs.length > 0 && (
        <ul>
          {dirs.map((d) => <Folder key={d} at={d} tree={tree} />)}
          {files.map((f) => <li key={f} className="tm-file">{last(f)}</li>)}
        </ul>
      )}
    </li>
  );
}

const reached = (g: Goal, e: Entry) =>
  (!g.cwd || e.r.cwd === g.cwd) && (!g.ran || e.r.ran === g.ran) && (!g.who || e.r.who === g.who) && (!g.says || e.r.output.includes(g.says))
  && (!g.has || e.r.dirs.includes(g.has) || g.has in e.r.files);

/** A terminal to practise in: the folder tree beside it, every step of a path, and who the answer comes from. */
export function Terminal({ data, id }: VizProps) {
  const start: Tree = { dirs: data.dirs as string[], files: (data.files as Record<string, string>) ?? {}, cwd: String(data.cwd) };
  const goals = (data.goals as Goal[]) ?? [];
  const [entries, setEntries] = useState<Entry[]>([]);
  const [done, setDone] = useState(0); // the goals are met one after the other
  const [line, setLine] = useState("");
  const [error, setError] = useState("");
  const log = useRef<HTMLDivElement>(null);
  const tree = entries.at(-1)?.r ?? start;
  // biome-ignore lint/correctness/useExhaustiveDependencies: every new answer scrolls to the end
  useEffect(() => { if (log.current) log.current.scrollTop = log.current.scrollHeight; }, [entries]);

  const enter = async () => {
    const typed = line.trim().replace(/^>\s*/, "");
    if (!typed) return;
    try {
      const r = await api.viz<Result>("terminal", { dirs: tree.dirs, files: tree.files, cwd: tree.cwd, line: typed });
      const entry = { line: typed, from: tree.cwd, r };
      setEntries([...entries, entry]);
      if (goals[done] && reached(goals[done], entry)) setDone(done + 1);
      setLine("");
      setError("");
    } catch (e) {
      setError(String((e as Error).message ?? e));
    }
  };
  const again = () => { setEntries([]); setDone(0); setLine(""); };

  return (
    <>
      <VizHead title={String(data.title ?? "Próbáld ki: szimulált terminál")} source={{ kind: "simulated", label: "szimulált terminál, a gépeden semmit sem változtat" }} />
      <div className="tm">
        <ul className="tm-tree" aria-label="Mappafa">{tree.dirs.filter((d) => !d.includes("/")).map((d) => <Folder key={d} at={d} tree={tree} />)}</ul>
        <div className="tm-log" ref={log} aria-live="polite">
          {entries.map((e, i) => (
            <div key={i} className={`tm-entry by-${e.r.who}`}>
              <div className="tm-line"><span>{win(e.from)}&gt;</span> {e.line}</div>
              {e.r.steps.length > 0 && (e.r.steps.length > 1 || e.r.steps[0].part.startsWith(".")) && (
                <div className="tm-steps">{e.r.steps.map((s, k) => <span key={k}><code>{s.part}</code> {!s.at ? "az ábrán kívül" : e.r.dirs.includes(s.at) || s.at in e.r.files ? last(s.at) : "nincs ilyen"}</span>)}</div>
              )}
              {e.r.output ? <><pre>{e.r.output}</pre><small>{WHO[e.r.who]}</small></> : <small>nincs válasz: sikerült</small>}
            </div>
          ))}
          <form className="tm-line" onSubmit={(e) => { e.preventDefault(); void enter(); }}>
            <label htmlFor={`${id}-sor`}>{win(tree.cwd)}&gt;</label>
            <input id={`${id}-sor`} value={line} maxLength={120} onChange={(e) => setLine(e.target.value)} spellCheck={false} autoComplete="off" autoCapitalize="none" placeholder={entries.length ? "" : "ide írd a parancsot, aztán Enter"} />
          </form>
          {error && <small className="tm-error">{error}</small>}
        </div>
      </div>
      <div className="viz-controls tm-foot">
        {goals.length > 0 && <ol className="tm-goals">{goals.map((g, i) => <li key={i} className={i < done ? "done" : ""}>{g.text}{i < done && <b> kész</b>}</li>)}</ol>}
        <button className="btn quiet" disabled={!entries.length} onClick={again}>Elölről</button>
      </div>
    </>
  );
}
