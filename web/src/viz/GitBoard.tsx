import { useEffect, useRef, useState } from "react";
import { api } from "../api";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

type Files = Record<string, string>;
interface Commit { id: string; message: string; files: Files }
interface State { work: Files; index: Files; commits: Commit[] }
interface Result extends State { output: string; ok: boolean; status: string; lost: string[] }
interface Goal { text: string; status?: string; lost?: boolean; commits?: number; work?: Files; ran?: string }

const same = (a: Files, b: Files) => Object.keys({ ...a, ...b }).every((k) => a[k] === b[k]);

/** What has to be true after a command for the goal to be met. */
const reached = (g: Goal, line: string, r: Result) =>
  (g.status === undefined || r.status === g.status) && (g.lost === undefined || r.lost.length > 0 === g.lost)
  && (g.commits === undefined || r.commits.length === g.commits) && (!g.ran || (r.ok && line.startsWith(g.ran)))
  && Object.entries(g.work ?? {}).every(([k, v]) => r.work[k] === v);

/** The three places of Git: the learner edits a file, types the commands, and sees which text got copied where. */
export function GitBoard({ data, id }: VizProps) {
  const start: State = { work: (data.work as Files) ?? {}, index: (data.index as Files) ?? {}, commits: (data.commits as Commit[]) ?? [] };
  const goals = (data.goals as Goal[]) ?? [];
  const [now, setNow] = useState<State>(start);
  const [log, setLog] = useState<{ line: string; r: Result }[]>([]);
  const [done, setDone] = useState(0); // the goals are met one after the other
  const [line, setLine] = useState("");
  const [error, setError] = useState("");
  const box = useRef<HTMLDivElement>(null);
  // biome-ignore lint/correctness/useExhaustiveDependencies: every new line scrolls to the end
  useEffect(() => { if (box.current) box.current.scrollTop = box.current.scrollHeight; }, [log]);
  const head = now.commits.at(-1)?.files ?? {};

  const enter = async () => {
    const typed = line.trim().replace(/^>\s*/, "");
    if (!typed) return;
    try {
      const r = await api.viz<Result>("gitboard", { ...now, line: typed });
      setNow({ work: r.work, index: r.index, commits: r.commits });
      setLog([...log, { line: typed, r }]);
      if (goals[done] && reached(goals[done], typed, r)) setDone(done + 1);
      setLine("");
      setError("");
    } catch (e) {
      setError(String((e as Error).message ?? e));
    }
  };
  const again = () => { setNow(start); setLog([]); setDone(0); setLine(""); setError(""); };
  const names = (files: Files) => Object.keys(files).sort();

  return (
    <>
      <VizHead title={String(data.title ?? "Hol tart a változás?")} source={{ kind: "simulated", label: "a Git kicsinyített modellje, a gépeden semmit sem változtat" }} />
      <div className="viz-canvas gb">
        <section>
          <h5>Munkamappa</h5>
          {names(now.work).map((f) => (
            <label key={f} className={now.work[f] === now.index[f] ? "" : "differs"}>
              <b>{f}</b>
              <input value={now.work[f]} maxLength={60} onChange={(e) => setNow({ ...now, work: { ...now.work, [f]: e.target.value } })} spellCheck={false} />
              <small>{!(f in now.index) ? "a Git még nem követi" : now.work[f] === now.index[f] ? "ugyanaz, mint az előkészített" : "eltér az előkészítettől"}</small>
            </label>
          ))}
          {!names(now.work).length && <p>üres</p>}
        </section>
        <section>
          <h5>Előkészítő terület</h5>
          {names(now.index).map((f) => (
            <div key={f} className={now.index[f] === head[f] ? "" : "differs"}>
              <b>{f}</b><span>{now.index[f]}</span>
              <small>{now.index[f] === head[f] ? "ugyanaz, mint az utolsó commitban" : "ez kerül a következő commitba"}</small>
            </div>
          ))}
          {!names(now.index).length && <p>üres</p>}
        </section>
        <section>
          <h5>Commitok</h5>
          {[...now.commits].reverse().map((c, i, all) => (
            <div key={c.id + i}>
              <b>{c.message}</b>
              {names(c.files).filter((f) => i === 0 || c.files[f] !== all[i + 1]?.files[f]).map((f) => <span key={f}>{f}: {c.files[f]}</span>)}
              <small>{c.id}{i === 0 && ", HEAD"}</small>
            </div>
          ))}
          {!now.commits.length && <p>még nincs</p>}
        </section>
      </div>
      <div className="tm-log gb-log" ref={box} aria-live="polite">
        {log.map(({ line: typed, r }, i) => (
          <div key={i} className="tm-entry">
            <div className="tm-line"><span>&gt;</span> {typed}</div>
            {r.output && <pre>{r.output}</pre>}
            {r.lost.length > 0 && <p className="gb-lost">Végleg elveszett: {r.lost.map((t) => `„${t}”`).join(", ")}. Ez a szöveg már egyik helyen sincs meg.</p>}
            {r.ok && !r.output && !r.lost.length && <small>{typed.includes("diff") ? "nincs különbség" : typed.includes("status") ? "nincs mit jelezni" : "nincs válasz: sikerült"}</small>}
          </div>
        ))}
        <form className="tm-line" onSubmit={(e) => { e.preventDefault(); void enter(); }}>
          <label htmlFor={`${id}-sor`}>&gt;</label>
          <input id={`${id}-sor`} value={line} maxLength={120} onChange={(e) => setLine(e.target.value)} spellCheck={false} autoComplete="off" autoCapitalize="none" placeholder={log.length ? "" : "például: git status --short"} />
        </form>
        {error && <small className="tm-error">{error}</small>}
      </div>
      <div className="viz-controls tm-foot">
        {goals.length > 0 && <ol className="tm-goals">{goals.map((g, i) => <li key={i} className={i < done ? "done" : ""}>{g.text}{i < done && <b> kész</b>}</li>)}</ol>}
        <button className="btn quiet" disabled={!log.length && same(now.work, start.work)} onClick={again}>Elölről</button>
      </div>
    </>
  );
}
