import { useEffect, useRef, useState } from "react";
import { chapterLabel } from "../labels";
import { api } from "../api";
import { IconCheck, IconPlay } from "../icons";
import { ago } from "../profile";
import { linkProps, navigate } from "../router";
import type { Coaching, RunResult, SituationResult, SituationRow, SituationView } from "../types";
import { Blocks } from "./Blocks";
import { CodeLines } from "../highlight";
import { Editor } from "./Editor";
import { LessonBox } from "./Mistakes";
import { ErrorExplanation, RunOutput } from "./Output";
import { StdinBox, usesInput } from "./Stdin";
import { useFiles } from "./Files";

const OUTCOME: Record<SituationRow["outcome"], string> = { open: "félbehagyva", solved: "megoldva", revealed: "megoldás megnézve" };

/** Practical problems the learner has not seen: does the knowledge work outside the chapter? */
export function Situations() {
  const [data, setData] = useState<Coaching | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { api.next().then(setData).catch((e) => setError((e as Error).message)); }, []);
  if (error) return <div className="error-box">A helyzetek nem tölthetők be: {error}</div>;
  if (!data) return <div className="loading">Betöltés…</div>;
  const draw = () => api.drawSituation().then((d) => navigate(`/helyzetek/${d.situation}/${d.seed}`)).catch((e) => setError((e as Error).message));

  return (
    <div className="dash situations">
      <header>
        <h1>Új helyzetek</h1>
        <p className="dash-lede">Gyakorlati feladatok, amelyek egyik fejezetben sem szerepelnek. Itt derül ki, hogy akkor is boldogulsz, ha nem a tanult példát kapod vissza.</p>
        <p>Ha már több fejezetet gyakoroltál, próbáld ki az <a {...linkProps("/osszetett")}>összetett feladatokat</a> is: azok nem mondják meg, melyik tudásra van szükség.</p>
      </header>
      {data.ready === 0 ? (
        <p>Az első helyzet akkor nyílik meg, amikor egy fejezetben legalább egy feladatot megoldottál. {data.steps[0] && <a {...linkProps(data.steps[0].link)}>{data.steps[0].title}</a>}</p>
      ) : (
        <div className="draw">
          <button className="btn primary" onClick={() => draw()}>{data.open ? `Folytatom: ${data.open.title}` : data.fresh > 0 ? "Kérek egy új helyzetet" : "Kérek egy korábbit, új adatokkal"}</button>
          <p className="small muted">
            {data.open
              ? "Előbb ezt fejezd be; utána kérhetsz másikat."
              : data.fresh > 0
                ? `${data.fresh} olyan helyzet vár, amelyet még nem láttál. A gyakorolt fejezetekből kapod őket.`
                : "A gyakorolt fejezetek minden helyzetét láttad már. Az ismert feladat új adatokkal gyakorlásnak számít; új helyzetet a következő fejezet hoz."}
          </p>
        </div>
      )}
      {data.attempts.length > 0 && (
        <section className="pack" aria-labelledby="done">
          <h2 id="done">Eddigi helyzeteid</h2>
          <ul className="attempts">
            {data.attempts.map((a) => (
              <li key={`${a.situation}-${a.seed}`}>
                <a {...linkProps(`/helyzetek/${a.situation}/${a.seed}`)}>{a.title}</a>
                <span className="small muted">{chapterLabel(a.number)}, {ago(a.ts)}{a.new ? "" : ", gyakorlás"}</span>
                <span className={`status ${a.outcome === "solved" ? "solved" : ""}`}>{OUTCOME[a.outcome]}</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}

export function SituationPage({ sid, seed }: { sid: string; seed: string }) {
  const [view, setView] = useState<SituationView | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { setView(null); api.situation(sid, seed).then(setView).catch((e) => setError((e as Error).message)); }, [sid, seed]);
  if (error) return <div className="error-box">{error}. <a {...linkProps("/helyzetek")}>Vissza a helyzetekhez</a></div>;
  if (!view) return <div className="loading">Betöltés…</div>;
  return view.kind === "read" ? <ReadingTask view={view} onChange={setView} /> : <Situation view={view} onChange={setView} />;
}

/** A program to follow by eye. The first answer counts, because the right one is shown after it. */
function ReadingTask({ view, onChange }: { view: SituationView; onChange: (v: SituationView) => void }) {
  const [answer, setAnswer] = useState(view.code ?? "");
  const [result, setResult] = useState<SituationResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const open = view.outcome === "open";
  const act = async (what: () => Promise<void>) => {
    setBusy(true);
    setError("");
    try { await what(); } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  const submit = () => act(async () => {
    await api.saveCode(view.chapter, view.item, answer);
    const r = await api.checkSituation(view.id, view.seed, answer);
    setResult(r);
    if (!r.almost) onChange(await api.situation(view.id, view.seed));
  });
  const giveUp = () => {
    if (window.confirm("Megnézed a megoldást? Ez a helyzet így nem számít megoldottnak.")) void act(async () => onChange(await api.revealSituation(view.id, view.seed)));
  };
  return (
    <div className="dash situation">
      <p className="small"><a {...linkProps("/helyzetek")}>Új helyzetek</a></p>
      <h1>{view.title}</h1>
      <div className="situation-task prose"><Blocks nodes={view.body.children ?? []} /></div>
      <div className="cell"><CodeLines code={view.program ?? ""} /></div>
      {open ? (
        <>
          <label className="reading-answer">
            <span>Ezt írja ki a program, soronként:</span>
            <textarea value={answer} onChange={(e) => setAnswer(e.target.value)} rows={8} spellCheck={false} autoCapitalize="off" />
          </label>
          <p className="small muted">Itt nem futtathatod a programot, és egyszer válaszolhatsz: utána megjelenik a valódi kimenet.</p>
          {result?.almost && <p className="diagnosis" role="status">Csak a szóközökben, a sortörésekben vagy a kis- és nagybetűkben tér el. Nézd át, és küldd be újra.</p>}
          <div className="btn-row">
            <button className="btn primary" onClick={submit} disabled={busy || !answer.trim()}><IconCheck /> Válasz beküldése</button>
            <button className="btn quiet" onClick={giveUp} disabled={busy}>Nem tudom, megnézem</button>
          </div>
        </>
      ) : (
        <>
          <div className="output" aria-live="polite">
            <span className={`verdict ${view.outcome === "solved" ? "ok" : "bad"}`}>{view.outcome === "solved" ? "✓ Pontosan ezt írja ki" : "✗ Ez elsőre nem sikerült"}</span>
            {result?.mistake && <p className="diagnosis"><b>Mi lehet a baj?</b> <Marked text={result.mistake} /></p>}
            <div className="compare">
              <div><div className="small muted">A te válaszod</div><pre>{answer.trim() || "(nem válaszoltál)"}</pre></div>
              <div><div className="small muted">A program kimenete</div><pre>{view.solution?.output}</pre></div>
            </div>
          </div>
          <aside className="box solution"><div className="box-head">Magyarázat</div><Blocks nodes={view.solution?.why.children ?? []} /></aside>
          {view.lesson !== null && <LessonBox chapter={view.chapter} item={view.item} initial={view.lesson} />}
          <a className="btn" {...linkProps("/helyzetek")}>Tovább a helyzetekhez</a>
        </>
      )}
      {error && <p className="small bad" role="alert">{error}</p>}
    </div>
  );
}

function Situation({ view, onChange }: { view: SituationView; onChange: (v: SituationView) => void }) {
  const [code, setCode] = useState(view.code ?? view.starter);
  const example = view.example ?? { output: "" }; // only a reading task has none
  const [stdin, setStdin] = useState(example.stdin ?? "");
  const [given] = useState(() => Object.entries(example.files ?? {}).map(([name, text]) => ({ name, text, encoding: example.encodings?.[name] })));
  const beside = useFiles(given);
  const [run, setRun] = useState<RunResult | null>(null);
  const [result, setResult] = useState<SituationResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const saved = useRef(code);

  useEffect(() => {
    if (code === saved.current) return;
    const t = window.setTimeout(() => {
      saved.current = code;
      api.saveCode(view.chapter, view.item, code).catch(() => { saved.current = ""; });
    }, 600);
    return () => window.clearTimeout(t);
  }, [code, view.chapter, view.item]);

  const act = async (what: () => Promise<void>) => {
    setBusy(true);
    setError("");
    try { await what(); } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  const check = () => act(async () => {
    setRun(null);
    const r = await api.checkSituation(view.id, view.seed, code);
    setResult(r);
    if (r.passed) onChange(await api.situation(view.id, view.seed));
  });
  const tryRun = () => act(async () => { setResult(null); setRun(await api.run(code, { stdin, files: beside.files })); });
  const reveal = () => {
    if (window.confirm("Megnézed a megoldást? Ez a helyzet így nem számít megoldottnak.")) void act(async () => onChange(await api.revealSituation(view.id, view.seed)));
  };

  return (
    <div className="dash situation">
      <p className="small"><a {...linkProps("/helyzetek")}>Új helyzetek</a></p>
      <h1>{view.title}</h1>
      <div className="situation-task prose"><Blocks nodes={view.body.children ?? []} /></div>
      <div className="example-io">
        {example.stdin !== null && example.stdin !== undefined && <div><div className="small muted">Ha a bemenet ez:</div><pre>{example.stdin || "(üres sor)"}</pre></div>}
        <div><div className="small muted">{example.call ? <>A <code>{example.call}</code> hívás értéke:</> : example.stdin != null ? "a program ezt írja ki:" : "A program kimenete ezekkel az adatokkal:"}</div><pre>{example.output || "(semmit)"}</pre></div>
        {Object.entries(example.written ?? {}).map(([name, text]) => <div key={name}><div className="small muted">{text === null ? <>Ez a fájl törlődik: <b>{name}</b></> : <><b>{name}</b>, a futás után:</>}</div>{text !== null && <pre>{text || "(üres)"}</pre>}</div>)}
        {example.stop && <div><div className="small muted">A program ezután leáll, 1-es kilépési kóddal és ezzel az üzenettel:</div><pre>{example.stop}</pre></div>}
      </div>
      <p className="small muted">{example.call ? "Az ellenőrzés meghívja a függvényedet, és a visszaadott értéket nézi, nem a kiírást. A függvény neve és a paraméterei pontosan a feladat szerintiek legyenek." : "A kiírt soroknak pontosan így kell kinézniük."}{example.stdin != null && <> Az <code>input()</code> kérdései nem számítanak a kimenetbe, azokat szabadon fogalmazhatod.</>}</p>
      <div className="cell">
        {beside.box}
        <Editor value={code} onChange={setCode} onRun={check} label="A megoldásod" minLines={8} />
        {usesInput(code) && <StdinBox value={stdin} onChange={setStdin} />}
        <div className="cell-foot">
          <button className="btn primary" onClick={check} disabled={busy || !code.trim()}><IconCheck /> {busy ? "Egy pillanat…" : "Ellenőrzés"}</button>
          <button className="btn" onClick={tryRun} disabled={busy}><IconPlay /> Futtatás</button>
        </div>
        {error && <p className="small bad" role="alert">{error}</p>}
        {run && <RunOutput result={run} />}
        {result && <Verdict r={result} />}
      </div>
      {view.outcome === "open" ? (
        view.tries > 0 || (result && !result.passed) ? <button className="btn quiet" onClick={reveal} disabled={busy}>Megoldás megnézése</button> : null
      ) : (
        <Settled view={view} />
      )}
    </div>
  );
}

function Settled({ view }: { view: SituationView }) {
  return (
    <>
      <aside className="box solution">
        <div className="box-head">Egy lehetséges megoldás</div>
        <div className="cell" style={{ margin: "0 0 0.8rem" }}><CodeLines code={view.solution?.code ?? ""} /></div>
        <Blocks nodes={view.solution?.why.children ?? []} />
      </aside>
      {view.lesson !== null && <LessonBox chapter={view.chapter} item={view.item} initial={view.lesson} />}
      <a className="btn" {...linkProps("/helyzetek")}>Tovább a helyzetekhez</a>
    </>
  );
}

const fileText = (files: Record<string, string | null> | undefined, name: string) => files?.[name] === null ? "(törölve)" : files?.[name] === undefined ? "(változatlan, vagy nincs ilyen fájl)" : files[name] || "(üres)";

export function Verdict({ r }: { r: SituationResult }) {
  if (r.error === "Timeout") return <div className="output"><div className="verdict bad">✗ A program nem állt le időben</div><p>Nézd meg a ciklusok feltételét: mitől lesz hamis?</p></div>;
  if (r.error) return <div className="output"><div className="verdict bad">✗ Az ellenőrzés nem futott le</div></div>;
  if (r.passed) return <div className="output" aria-live="polite"><span className="verdict ok">✓ Jó megoldás: mind a {r.total} esetben helyes</span></div>;
  const f = r.failed;
  return (
    <div className="output" aria-live="polite">
      <div className="verdict bad">✗ {r.total} esetből {r.right} jó</div>
      {r.mistake && <p className="diagnosis"><b>Mi lehet a baj?</b> <Marked text={r.mistake} /></p>}
      {f && (
        <>
          <p className="small">{f.shown ? "A példában megadott esetnél:" : "Egy olyan esetnél, amely a feladatban nem szerepel:"} {f.values && Object.entries(f.values).map(([k, v]) => `${k} = ${String(v)}`).join(", ")}</p>
          {f.stdin !== undefined && <><div className="small muted">Bemenet</div><pre>{f.stdin.trim() ? f.stdin : "(üres sor)"}</pre></>}
          {Object.entries(f.files ?? {}).map(([name, text]) => <div key={name}><div className="small muted">Fájl: {name}</div><pre>{text || "(üres)"}</pre></div>)}
          {f.call && <><div className="small muted">Hívás</div><pre>{f.call}</pre></>}
          {f.error ? (
            <>
              <pre style={{ color: "var(--red)" }}>{f.error.type}{f.error.line ? ` (${f.error.line}. sor)` : ""}: {f.error.message}</pre>
              {f.explanation && <ErrorExplanation e={f.explanation} />}
            </>
          ) : (
            <div className="compare">
              <div><div className="small muted">{f.call ? "A te függvényed értéke" : "Kimenet"}</div><pre>{f.actual || "(üres)"}</pre></div>
              <div><div className="small muted">{f.call ? "Várt érték" : "Várt kimenet"}</div><pre>{f.expected || "(üres)"}</pre></div>
            </div>
          )}
          {!f.error && [...new Set([...Object.keys(f.written ?? {}), ...Object.keys(f.wrote ?? {})])].filter((name) => f.written?.[name] !== f.wrote?.[name]).map((name) => (
            <div className="compare" key={name}>
              <div><div className="small muted">{name}, ahogy a programod hagyta</div><pre>{fileText(f.wrote, name)}</pre></div>
              <div><div className="small muted">{name}, ahogy kellene</div><pre>{fileText(f.written, name)}</pre></div>
            </div>
          ))}
          {!f.error && f.stop !== f.stopped && (
            <div className="compare">
              <div><div className="small muted">Így ért véget</div><pre>{f.stopped ?? "(végigfutott, 0-s kilépési kóddal)"}</pre></div>
              <div><div className="small muted">Így kellene véget érnie</div><pre>{f.stop ?? "(végigfut, 0-s kilépési kóddal)"}</pre></div>
            </div>
          )}
          {f.almost && <p className="small">Csak a szóközökben vagy a kis- és nagybetűkben tér el.</p>}
        </>
      )}
    </div>
  );
}

/** Short texts from the engine may hold `code` spans. */
export function Marked({ text }: { text: string }) {
  return <>{text.split("`").map((part, k) => (k % 2 ? <code key={k}>{part}</code> : part))}</>;
}

/** The next steps for this learner, each with its reason. */
export function NextSteps({ skipChapter }: { skipChapter?: string }) {
  const [data, setData] = useState<Coaching | null>(null);
  useEffect(() => { api.next().then(setData).catch(() => setData(null)); }, []);
  // the yellow card above already leads to the chapter in progress
  const steps = data?.steps.filter((s) => !(s.kind === "chapter" && s.chapter === skipChapter)) ?? [];
  if (steps.length === 0) return null;
  return (
    <section className="pack" aria-labelledby="next">
      <h2 id="next">Ezt ajánljuk most</h2>
      <ol className="next-steps">
        {steps.map((s) => (
          <li key={s.link + s.title}>
            <a {...linkProps(s.link)}>{s.kind === "repeat" ? `Nézd át újra: ${s.title}` : s.title}</a>
            <span className="small muted">{s.reason}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
