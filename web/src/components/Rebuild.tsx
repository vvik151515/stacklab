import { useEffect, useRef, useState } from "react";
import { capital, theChapter } from "../labels";
import { api } from "../api";
import { ChapterContext, params, slug, textOf, useChapter } from "../chapter";
import { CodeLines } from "../highlight";
import { IconCheck, IconPlay } from "../icons";
import { linkProps } from "../router";
import type { AstNode, CheckResult, RebuildRow, RunResult } from "../types";
import { Blocks } from "./Blocks";
import { Editor } from "./Editor";
import { CheckList } from "./Exercise";
import { RunOutput } from "./Output";
import { StdinBox, usesInput } from "./Stdin";
import { useGiven } from "./Files";
import { collect, useChapterData } from "./useChapterData";

/** An exercise solved at least a week ago, to be written again without the old solution (ADR 0026). */
export function Rebuild({ r }: { r: RebuildRow }) {
  const [open, setOpen] = useState(r.draft !== null);
  const { ctx, error } = useChapterData(r.chapter);
  const node = ctx && collect(ctx.chapter.body, (n) => n.type === "directive" && ["exercise", "exam"].includes(String(n.attrs?.name)) && params(n).id === r.item)[0];
  return (
    <section className="pack" aria-labelledby="ujra">
      <h2 id="ujra">Újra, üres lapról</h2>
      <p>
        {theChapter(r.number, true)} egyik feladatát {r.days} napja {r.times ? "írtad meg újra" : "oldottad meg"}. Meg tudod írni a régi megoldásod nélkül is?
        A tudásszintedet nem változtatja meg, mert ismert feladat; azt mutatja meg, mi maradt meg belőle.
      </p>
      {!open && <button className="btn primary" onClick={() => setOpen(true)}>Megírom újra</button>}
      {open && error && <div className="error-box">A feladat nem tölthető be: {error}</div>}
      {open && ctx && node && <ChapterContext.Provider value={ctx}><Sheet n={node} r={r} /></ChapterContext.Provider>}
    </section>
  );
}

function Sheet({ n, r }: { n: AstNode; r: RebuildRow }) {
  const { chapter, index } = useChapter();
  const p = params(n);
  const item = `ujra-${r.item}`;
  const starter = index.starters[r.item] ?? "";
  const repair = p.kind === "debug" || p.kind === "fix"; // the faulty program is the task itself
  const start = r.draft ?? (repair ? starter : "");
  const old = chapter.progress.code[r.item];
  const [code, setCode] = useState(start);
  const [stdin, setStdin] = useState(p.check ? chapter.check_inputs?.[p.check] ?? "" : "");
  const [result, setResult] = useState<CheckResult | null>(null);
  const [run, setRun] = useState<RunResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [failed, setFailed] = useState("");
  const beside = useGiven(r.item);
  const saved = useRef(start);
  const done = result?.passed ?? false;

  const save = async () => {
    if (code === saved.current) return;
    await api.saveCode(chapter.id, item, code);
    saved.current = code;
  };
  useEffect(() => {
    const timer = window.setTimeout(() => { save().catch(() => undefined); }, 600);
    return () => window.clearTimeout(timer);
  });

  const act = async (what: () => Promise<void>) => {
    setBusy(true);
    setFailed("");
    try {
      await save(); // before the check, so a finished version is never newer than its result
      await what();
    } catch (e) {
      setFailed((e as Error).message);
    } finally {
      setBusy(false);
    }
  };
  const check = () => act(async () => { setRun(null); setResult(await api.rebuild(chapter.id, r.item, code, p.data)); });
  const tryRun = () => act(async () => { setResult(null); setRun(await api.run(code, { chapter: chapter.id, data: p.data, stdin, files: beside.files })); });

  return (
    <div className="task rebuild">
      <div className="task-head"><h4>{capital(chapter.names[r.item] ?? "feladat")}</h4></div>
      <div className="task-body"><Blocks nodes={n.children ?? []} /></div>
      <div className="cell">
        {!done && beside.box}
        {done ? <CodeLines code={code} /> : <Editor value={code} onChange={setCode} onRun={check} label="A feladat újraírása" minLines={6} />}
        {!done && usesInput(code) && <StdinBox value={stdin} onChange={setStdin} />}
        {!done && (
          <div className="cell-foot">
            <button className="btn primary" onClick={check} disabled={busy}><IconCheck /> {busy ? "Dolgozik…" : "Ellenőrzés"}</button>
            <button className="btn" onClick={tryRun} disabled={busy}><IconPlay /> Futtatás</button>
            {!repair && starter && code.trim() === "" && <button className="btn quiet" onClick={() => setCode(starter)}>Kérem a kiinduló kódot</button>}
          </div>
        )}
        {run && <RunOutput result={run} />}
        {result && <CheckList r={result} />}
      </div>
      {failed && <p className="small" style={{ color: "var(--red)" }}>Nem sikerült: {failed}</p>}
      {done ? (
        <Compare old={old} now={code} r={r} />
      ) : (
        <p className="small muted">
          Elakadtál? Írd le magadnak, melyik lépésnél, és csak utána nézd meg <a {...linkProps(`/olvaso/${r.chapter}#feladat-${r.item}`)}>a fejezetben</a>. Amit itt írtál, megmarad.
        </p>
      )}
    </div>
  );
}

/** The two versions next to each other, and one question about the difference; the answer becomes a note of the chapter. */
function Compare({ old, now, r }: { old: string | undefined; now: string; r: RebuildRow }) {
  const { chapter } = useChapter();
  const [text, setText] = useState("");
  const [state, setState] = useState<"" | "saved" | "failed">("");
  const same = old !== undefined && old.trim() === now.trim();
  const save = async () => {
    const heading = collect(chapter.body, (n) => n.type === "heading" && slug(textOf(n)) === r.section)[0];
    try {
      await api.addNote({ chapter: chapter.id, section: r.section ?? "", title: heading ? textOf(heading) : "", text: `Újraírás, ${chapter.names[r.item] ?? "feladat"}: ${text.trim()}` });
      setState("saved");
    } catch {
      setState("failed");
    }
  };
  return (
    <div className="rebuild-after">
      {same ? (
        <p>Szóról szóra ugyanaz lett, mint a régi megoldásod.</p>
      ) : old !== undefined ? (
        <div className="versions">
          <div><div className="small muted">A régi megoldásod</div><div className="cell"><CodeLines code={old} /></div></div>
          <div><div className="small muted">A mostani</div><div className="cell"><CodeLines code={now} /></div></div>
        </div>
      ) : null}
      {r.section && (state === "saved" ? (
        <p>Elmentve a <a {...linkProps("/jegyzetek")}>jegyzeteid</a> közé.</p>
      ) : (
        <>
          <label htmlFor="maskepp">{same ? "Miért így oldottad meg? Írd le egy mondatban." : "Mit csinálsz ma másképp, és miért?"}</label>
          <textarea id="maskepp" value={text} onChange={(e) => setText(e.target.value)} />
          <div className="btn-row"><button className="btn" onClick={save} disabled={text.trim() === ""}>Mentés a jegyzeteim közé</button>
            {state === "failed" && <span className="small" style={{ color: "var(--red)" }}>Nem sikerült menteni, próbáld újra.</span>}</div>
        </>
      ))}
    </div>
  );
}
