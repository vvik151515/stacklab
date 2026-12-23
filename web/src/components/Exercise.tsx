import { useEffect, useRef, useState } from "react";
import { capital } from "../labels";
import { api } from "../api";
import { article, earlierWork, params, useChapter } from "../chapter";
import { IconCheck, IconPlay, IconReset, IconStep } from "../icons";
import type { AstNode, CheckResult, GivenFile, RunResult, TraceResult, TrialRun } from "../types";
import { CodeLines } from "../highlight";
import { Blocks } from "./Blocks";
import { OwnTrials } from "./Challenges";
import { Level } from "./CodeCell";
import { Editor } from "./Editor";
import { drawable, Flow } from "./Flow";
import { FolderTask } from "./FolderTask";
import { LessonBox } from "./Mistakes";
import { ErrorExplanation, RunOutput } from "./Output";
import { ProjectPlan, ProjectReview, Stuck, Understood, usePlan } from "./ProjectPlan";
import { Puzzle } from "./Puzzle";
import { StdinBox, usesInput } from "./Stdin";
import { useGiven } from "./Files";
import { Tracer } from "./Tracer";
import { useWide, WideButton } from "./Wide";
import { linkProps } from "../router";

const KIND: Record<string, string> = { program: "program", modify: "átírás", fix: "javítás", read: "kódolvasás", design: "tervezés", debug: "hibakeresés", predict: "jóslás", parsons: "sorrendbe rakás" };
/** The practice ladder (ADR 0012): guided, then independent, then a problem the chapter has not shown. */
const LADDER: Record<string, { label: string; tip: string }> = {
  try: { label: "Próba", tip: "Néhány sor arról, amit most olvastál; nem számít bele a tudásszintbe" },
  guided: { label: "Vezetett", tip: "Lépésről lépésre, a példák mintájára" },
  independent: { label: "Önálló", tip: "Egyedül oldod meg, a segítségek kérhetők" },
  transfer: { label: "Új helyzet", tip: "Olyan probléma, amelyet a fejezet nem mutatott meg" },
};

/** An exercise: task, editor, automatic checks, a hint ladder and the worked solution. */
export function Exercise({ n }: { n: AstNode }) {
  const ctx = useChapter();
  const { chapter, index, record, item, updateItem } = ctx;
  const p = params(n);
  const id = p.id ?? "";
  const name = String(n.attrs?.name);
  // a project in a program thread continues the program from the previous chapter
  const thread = name === "project" && p.thread && chapter.path.thread?.id === p.thread ? chapter.path.thread : null;
  const saveId = thread ? thread.item : id;
  const { reached, own: ownBefore, code: carried } = earlierWork(ctx, p.follows);
  const starter = thread ? thread.own_start ?? thread.start ?? index.starters[id] ?? "" : carried ?? index.starters[id];
  const hints = index.hints[id] ?? [];
  const solution = index.solutions[id];
  const reference = thread?.reference ?? index.references[id];
  const others = index.others[id] ?? [];
  const checkable = Boolean(p.check) && chapter.checks.includes(p.check);
  const hasCode = starter !== undefined || checkable || Boolean(thread);
  const inFolder = p.place === "folder"; // done outside the app; what is saved here is the path (ADR 0029)
  const progress = item(id);
  const [code, setCode] = useState(chapter.progress.code[saveId] ?? starter ?? "");
  const [result, setResult] = useState<CheckResult | null>(null);
  const [run, setRun] = useState<RunResult | null>(null);
  const [trace, setTrace] = useState<{ code: string; result: TraceResult } | null>(null);
  const [busy, setBusy] = useState(false);
  const [refused, setRefused] = useState("");
  // the check file's sample input, so "Futtatás" behaves like the check out of the box
  const [stdin, setStdin] = useState(p.check ? chapter.check_inputs?.[p.check] ?? "" : "");
  const beside = useGiven(id);
  const [shown, setShown] = useState(progress?.hints ?? 0);
  const [revealed, setRevealed] = useState(Boolean(progress?.revealed));
  // a project, an exam and a problem of a new kind start with a plan (ADR 0018, ADR 0031)
  const planned = name === "project" || ((name === "exam" || p.ladder === "transfer") && !inFolder && !p.follows);
  const planItem = thread ? `plan-${thread.id}` : planned && checkable ? `plan-${id}` : null;
  const shape = chapter.trials[id];
  const [wide, setWide] = useWide();
  // a smaller task needs no plan, but one can still ask whether the task was understood (ADR 0033)
  const casesItem = planItem ?? (shape && p.ladder !== "try" && p.kind !== "debug" && !inFolder ? `plan-${id}` : null);
  const plan = usePlan(casesItem, shape);
  const puzzled = chapter.puzzles.includes(id);
  const earlier = chapter.recalls[id] ?? [];
  const [own, setOwnRuns] = useState<TrialRun[] | null>(null);
  const [unplanned, setUnplanned] = useState(chapter.progress.code[saveId] !== undefined);
  const timer = useRef<number>(0);
  const saved = useRef(chapter.progress.code[saveId] ?? starter ?? "");
  useEffect(() => {
    // the earlier task was solved while this page is open: continue from it, unless something is written here already
    if (carried === undefined || chapter.progress.code[saveId] !== undefined) return;
    saved.current = carried;
    setCode(carried);
  }, [carried, chapter, saveId]);

  useEffect(() => {
    window.clearTimeout(timer.current);
    if (!hasCode || code === saved.current) return;
    timer.current = window.setTimeout(() => {
      saved.current = code;
      chapter.progress.code[saveId] = code; // a task that follows this one starts from here
      api.saveCode(chapter.id, saveId, code).catch(() => { saved.current = ""; });
    }, 600);
  }, [code, hasCode, chapter, saveId]);

  const touched = Boolean(progress) || chapter.progress.code[saveId] !== undefined;
  const restart = async () => {
    if (!window.confirm("Elölről kezded ezt a feladatot? A megírt kódod, a próbálkozásaid és a kért segítségek törlődnek; előtte mentés készül.")) return;
    window.clearTimeout(timer.current);
    await api.reset({ scope: "item", chapter: chapter.id, items: [...new Set([id, saveId, `ujra-${id}`, ...(casesItem ? [casesItem] : [])])] });
    location.hash = `feladat-${id}`;
    location.reload();
  };

  const check = async () => {
    setBusy(true);
    setTrace(null);
    setOwnRuns(null);
    setRun(null);
    setRefused("");
    try {
      const r = await api.check(chapter.id, id, code, p.data);
      setResult(r);
      if (r.passed && !inFolder) chapter.progress.code[saveId] = code;
      updateItem(id, { attempts: (progress?.attempts ?? 0) + 1, solved: progress?.solved || r.passed });
    } catch (e) {
      if (!inFolder) throw e;
      setResult(null);
      setRefused(e instanceof Error ? e.message : String(e));
    } finally {
      setBusy(false);
    }
  };
  const tryRun = async () => {
    setBusy(true);
    setOwnRuns(null);
    setTrace(null);
    setResult(null);
    try {
      const r = await api.run(code, { chapter: chapter.id, data: p.data, stdin, files: beside.files });
      setRun(r);
      record(id, "run", { exit_code: r.exit_code });
    } finally {
      setBusy(false);
    }
  };
  const follow = async () => {
    if (trace) { setTrace(null); return; }
    setBusy(true);
    setRun(null);
    setResult(null);
    setOwnRuns(null);
    try {
      setTrace({ code, result: await api.trace(code, stdin, { chapter: chapter.id, data: p.data, files: beside.files }) });
    } finally {
      setBusy(false);
    }
  };
  const ownCases = async () => {
    setBusy(true);
    setRun(null);
    setResult(null);
    setTrace(null);
    try {
      setOwnRuns(await api.planRun(chapter.id, id, code, plan.text.cases));
    } finally {
      setBusy(false);
    }
  };
  /** The steps of the plan become comments under what is there already; the code goes below each of them. */
  const addSteps = (comments: string) => {
    setUnplanned(true);
    if (!code.includes(comments)) setCode(`${code.trimEnd()}${code.trim() ? "\n\n" : ""}${comments}\n`);
  };
  const nextHint = () => {
    const level = shown + 1;
    setShown(level);
    record(id, "hint", { level });
    updateItem(id, { hints: level });
  };
  const reveal = () => {
    setRevealed(true);
    record(id, "reveal");
    updateItem(id, { revealed: true });
  };

  const attempts = progress?.attempts ?? 0;
  const status = progress?.solved ? "Megoldva" : attempts ? `${attempts} próbálkozás` : "";
  const title = capital(chapter.names[id] ?? "feladat");
  return (
    <section className={`task ${p.ladder === "try" ? "try" : ""} ${wide ? "wide" : ""}`} id={`feladat-${id}`} aria-label={title}>
      {thread && <span id={`projekt-${thread.id}`} />}
      <div className="task-head">
        <h4>{title}</h4>
        <span className="btn-row">
          {p.ladder && LADDER[p.ladder] && <span className={`rung rung-${p.ladder}`} title={LADDER[p.ladder].tip}>{LADDER[p.ladder].label}</span>}
          {p.kind && <span className="tag">{KIND[p.kind] ?? p.kind}</span>}
          {earlier.length > 0 && <span className="tag" title="Olyasmi is kell hozzá, amit egy korábbi fejezetben tanultál. Hogy mi az, azt neked kell megtalálnod.">Régi tudás is kell</span>}
          {p.level && <Level n={Number(p.level)} />}
          {hasCode && !inFolder && <WideButton wide={wide} onToggle={setWide} />}
          {touched && <button className="btn quiet small" onClick={restart}><IconReset /> Elölről</button>}
          {status && <span className={`status ${progress?.solved ? "solved" : ""}`}>{status}</span>}
        </span>
      </div>
      <div className="task-body"><Blocks nodes={n.children ?? []} /></div>
      {thread && (
        <p className="thread-start small">
          {thread.own_start
            ? `Kiindulás: a saját programod ${article(thread.own_number ?? null)} ${thread.own_number}. fejezetből.`
            : thread.start
              ? `Kiindulás: a program ${article(thread.previous_number)} ${thread.previous_number}. fejezet végi mintaváltozata (a sajátod akkor jelenik meg itt, ha ott megírtad).`
              : "Itt kezdődik a program; a következő fejezetek ebből a kódból indulnak."}
          {Boolean(thread.skipped?.length) && ` Kimaradt: ${thread.skipped!.map((k) => `${k}.`).join(", ")} fejezet. Az ottani újdonságok hiányoznak belőle; pótold őket előbb ott, vagy folytasd az előző fejezet mintájával.`}
          {Boolean(thread.skipped?.length) && thread.start && (
            <> <button className="btn quiet small" onClick={() => (code === starter || window.confirm("A minta felülírja, amit ebben a fejezetben írtál. A korábbi fejezetek programja megmarad.")) && setCode(thread.start!)}>Az előző fejezet mintájának betöltése</button></>
          )}
        </p>
      )}
      {p.follows && (
        <p className="thread-start small">
          {!reached
            ? <>Ez a feladat a <a href={`#feladat-${p.follows}`}>{chapter.names[p.follows]}</a> megoldására épül. Előbb azt oldd meg, és itt a saját kódodból folytathatod.</>
            : ownBefore
              ? <>Kiindulás: a saját megoldásod, <a href={`#feladat-${p.follows}`}>{chapter.names[p.follows]}</a>.</>
              : <>Kiindulás: a mintamegoldás, <a href={`#feladat-${p.follows}`}>{chapter.names[p.follows]}</a>.</>}
        </p>
      )}
      {planItem && <ProjectPlan plan={plan} continues={Boolean(thread)} skipped={unplanned} onSkip={() => setUnplanned(true)} id={id} shape={shape} onSteps={addSteps} />}
      {casesItem && !planItem && shape && reached && <Understood id={id} plan={plan} shape={shape} />}
      {inFolder && hasCode && (!planItem || unplanned || plan.ready) && (
        <>
          <FolderTask chapter={chapter.id} id={id} start={Boolean(p.start)} path={code} onPath={setCode} onCheck={check} busy={busy} error={refused} />
          {result && <CheckList r={result} />}
          {planItem && (result?.passed || progress?.solved) && <ProjectReview plan={plan} />}
        </>
      )}
      {!inFolder && hasCode && reached && (!planItem || unplanned || plan.ready) && (
        <div className="cell">
          {beside.box}
          <Editor value={code} onChange={setCode} onRun={checkable ? check : tryRun} label={`${title}, a megoldásod`} minLines={6} />
          {usesInput(code) && <StdinBox value={stdin} onChange={setStdin} />}
          <div className="cell-foot">
            {checkable && (
              <button className="btn primary" onClick={check} disabled={busy}><IconCheck /> {busy ? "Ellenőrzés…" : "Ellenőrzés"}</button>
            )}
            <button className={checkable ? "btn" : "btn primary"} onClick={tryRun} disabled={busy}><IconPlay /> Futtatás</button>
            <button className="btn" onClick={follow} disabled={busy}><IconStep /> {trace ? "Lépések bezárása" : "Lépésenként"}</button>
            {casesItem && plan.text.cases.length > 0 && <button className="btn" onClick={ownCases} disabled={busy}>Saját próbáim</button>}
            {starter !== undefined && code !== starter && (
              <button className="btn quiet" onClick={() => setCode(starter)}><IconReset /> Kiinduló kód</button>
            )}
          </div>
          {run && <RunOutput result={run} />}
          {own && <OwnTrials rows={own} />}
          {trace && <Tracer code={trace.code} trace={trace.result} />}
          {result && <CheckList r={result} />}
          {planItem && (result?.passed || progress?.solved) && <ProjectReview plan={plan} />}
        </div>
      )}
      {checkable && name !== "project" && p.ladder !== "try" && ((result?.passed && attempts > 1) || (revealed && attempts > 0 && !progress?.solved)) && (
        <div className="hints"><LessonBox chapter={chapter.id} item={id} /></div>
      )}
      {earlier.length > 0 && (progress?.solved || revealed || attempts > 2) && (
        <div className="thread-start small">
          {progress?.solved ? "Ezt hoztad magaddal korábbról:" : "Ha itt akadtál el, ide érdemes visszamenni:"}
          <ul>
            {earlier.map((e) => (
              <li key={e.chapter + e.objective}><a {...linkProps(`/olvaso/${e.chapter}`)}>{e.number}. fejezet: {e.hu}</a>. {e.objective}</li>
            ))}
          </ul>
        </div>
      )}
      {reached && (hints.length > 0 || solution) && (
        <div className="hints">
          {p.ladder === "independent" && !progress?.solved && <Stuck />}
          {hints.slice(0, shown).map((h, k) => (
            <div className="hint" key={k}>
              <span className="hint-level">{k + 1}. segítség</span>
              <Blocks nodes={h.children ?? []} />
            </div>
          ))}
          {puzzled && shown > hints.length && !revealed && <Puzzle id={id} data={p.data} />}
          <div className="btn-row" style={{ margin: "0.5rem 0" }}>
            {puzzled && shown === hints.length && !progress?.solved && !revealed && (
              <button className="btn quiet" onClick={nextHint} disabled={attempts === 0} title={attempts === 0 ? "Előbb próbáld meg magad" : undefined}>Adj darabokat, összerakom</button>
            )}
            {shown < hints.length && (
              <button className="btn quiet" onClick={nextHint}>
                {shown === 0 ? "Kérek egy kis segítséget" : "Kérek még segítséget"} ({shown + 1}/{hints.length})
              </button>
            )}
            {solution && !revealed && (
              <button className="btn quiet" onClick={reveal} disabled={hasCode && attempts === 0 && shown < hints.length} title={hasCode && attempts === 0 ? "Előbb próbáld meg, vagy nézd meg a segítségeket" : undefined}>
                {progress?.solved ? others.length > 0 ? "Összehasonlítom más megoldásokkal" : "Összehasonlítom a mintával" : "Megoldás megnézése"}
              </button>
            )}
          </div>
          {solution && revealed && (
            <aside className="box solution">
              <div className="box-head">Megoldás, magyarázattal</div>
              <Blocks nodes={solution.children ?? []} />
              {reference !== undefined && (
                <>
                  <p className="small muted" style={{ margin: "0.8rem 0 0.3rem" }}>{planItem ? "Egy lehetséges megvalósítás. A tiéd felépítése ettől eltérhet; az számít, hogy az ellenőrzések átmennek rajta, és el tudod magyarázni:" : "A mintamegoldás, amelyen az ellenőrzések átmennek:"}</p>
                  <Shown code={reference} stdin={stdin} data={p.data} files={beside.files} still={inFolder} />
                  {hasCode && !planItem && <button className="btn quiet" style={{ marginTop: "0.5rem" }} onClick={() => setCode(reference)}>Betöltés a szerkesztőbe</button>}
                </>
              )}
              {others.map((o) => (
                <div key={o.name}>
                  <p className="small muted" style={{ margin: "0.8rem 0 0.3rem" }}>Egy másik jó út: <b>{o.name}</b></p>
                  <Shown code={o.code} stdin={stdin} data={p.data} files={beside.files} still={inFolder} />
                </div>
              ))}
            </aside>
          )}
        </div>
      )}
    </section>
  );
}

/** A solution to read. It can be stepped through too: this is often where a compact line is met first. */
function Shown({ code, stdin, data, files, still }: { code: string; stdin: string; data?: string; files: GivenFile[]; still: boolean }) {
  const { chapter } = useChapter();
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [drawn, setDrawn] = useState(false);
  const follow = async () => {
    if (trace) { setTrace(null); return; }
    setBusy(true);
    try { setTrace(await api.trace(code, stdin, { chapter: chapter.id, data, files })); } finally { setBusy(false); }
  };
  return (
    <div className="cell" style={{ margin: 0 }}>
      {trace ? <Tracer code={code} trace={trace} /> : <CodeLines code={code} />}
      {drawn && !trace && <Flow source={code} />}
      <div className="cell-foot">
        {!still && <button className="btn quiet" onClick={follow} disabled={busy}><IconStep /> {trace ? "Vissza a kódhoz" : "Lépésenként"}</button>}
        {!trace && drawable(code) && <button className="btn quiet" aria-pressed={drawn} onClick={() => setDrawn(!drawn)}>Folyamatábra</button>}
      </div>
    </div>
  );
}

export function CheckList({ r }: { r: CheckResult }) {
  if (!r.loaded)
    return (
      <div className="output">
        <div className="verdict bad">✗ Az ellenőrzés nem indult el: {r.load_error?.type}{r.load_error?.line ? `, ${r.load_error.line}. sor` : ""}</div>
        <pre>{r.load_error?.message}</pre>
        {r.explanation && <ErrorExplanation e={r.explanation} />}
      </div>
    );
  const passed = r.checks.filter((c) => c.passed).length;
  return (
    <div aria-live="polite">
      <div className="output">
        <span className={`verdict ${r.passed ? "ok" : "bad"}`}>
          {r.passed ? "✓ Minden ellenőrzés sikeres" : `${passed} / ${r.checks.length} ellenőrzés sikeres`}
        </span>
      </div>
      <ul className="results">
        {r.checks.map((c) => (
          <li key={c.name} className={c.passed ? "pass" : "fail"}>
            <span className="mark">{c.passed ? "✓" : "✗"}</span>
            <span>
              {c.title}
              {c.message && <div className="msg">{c.message}</div>}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
