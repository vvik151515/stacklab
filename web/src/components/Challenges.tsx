import { useEffect, useRef, useState } from "react";
import { api } from "../api";
import { CodeLines } from "../highlight";
import { IconCheck, IconPlay } from "../icons";
import { ago } from "../profile";
import { linkProps, navigate } from "../router";
import type { ChallengeList, ChallengeRow, ChallengeView, RunResult, SituationResult, TrialResult, TrialRun } from "../types";
import { Blocks } from "./Blocks";
import { Editor } from "./Editor";
import { Flow } from "./Flow";
import { RunOutput } from "./Output";
import { Stuck } from "./ProjectPlan";
import { Marked, Verdict } from "./Situations";
import { StdinBox, usesInput } from "./Stdin";

const RESULT: Record<ChallengeRow["result"], string> = { open: "félbehagyva", alone: "önállóan", helped: "segítséggel", revealed: "megoldás megnézve" };

function listed(numbers: number[]) {
  const last = numbers[numbers.length - 1];
  return numbers.length > 1 ? `${numbers.slice(0, -1).map((n) => `${n}.`).join(", ")} és ${last}.` : `${last}.`;
}

/** Problems that combine several chapters and do not say which ones (ADR 0025). */
export function Challenges() {
  const [data, setData] = useState<ChallengeList | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { api.challenges().then(setData).catch((e) => setError((e as Error).message)); }, []);
  if (error) return <div className="error-box">A feladatok nem tölthetők be: {error}</div>;
  if (!data) return <div className="loading">Betöltés…</div>;
  const draw = () => api.drawChallenge().then((d) => navigate(`/osszetett/${d.challenge}/${d.seed}`)).catch((e) => setError((e as Error).message));
  const firsts = data.first.alone + data.first.helped + data.first.revealed;
  return (
    <div className="dash situations">
      <header>
        <p className="small"><a {...linkProps("/helyzetek")}>Új helyzetek</a></p>
        <h1>Összetett feladatok</h1>
        <p className="dash-lede">Egy probléma, több fejezet tudása. A feladat azt mondja meg, mire van szükség, azt nem, hogy mivel oldd meg. Ezt neked kell felismerned.</p>
      </header>
      {data.ready > 0 && (
        <div className="draw">
          <button className="btn primary" onClick={draw}>{data.open ? `Folytatom: ${data.open.title}` : data.fresh > 0 ? "Kérek egy összetett feladatot" : "Kérek egy korábbit, új adatokkal"}</button>
          <p className="small muted">
            {data.open ? "Előbb ezt fejezd be; utána kérhetsz másikat." : data.fresh > 0 ? `${data.fresh} feladat vár, amelyet még nem láttál. Szánj rá időt: egy ilyen feladat nem pár perces.` : "Mindet láttad már, ami eddig megnyílt. Új adatokkal gyakorlásnak jó, de az önállóságodat már csak az első találkozás mutatja."}
          </p>
        </div>
      )}
      {data.needs.length > 0 && <p>{data.ready > 0 ? "A következő" : "Az első"} feladat akkor nyílik meg, ha {data.needs.length > 1 ? "ezekben a fejezetekben" : "ebben a fejezetben"} is megoldottál legalább egy feladatot: {listed(data.needs)} fejezet.</p>}
      {firsts > 0 && (
        <section className="pack" aria-labelledby="alone">
          <h2 id="alone">Mennyire megy önállóan?</h2>
          <p>{firsts} új feladatból <b>{data.first.alone}</b> sikerült segítség nélkül, {data.first.helped} segítséggel, {data.first.revealed} esetben megnézted a megoldást.</p>
          <p className="small muted">Csak az első találkozás számít. Néhány feladatból még ne vonj le messzemenő következtetést.</p>
        </section>
      )}
      {data.attempts.length > 0 && (
        <section className="pack" aria-labelledby="done">
          <h2 id="done">Eddigi feladataid</h2>
          <ul className="attempts">
            {data.attempts.map((a) => (
              <li key={`${a.challenge}-${a.seed}`}>
                <a {...linkProps(`/osszetett/${a.challenge}/${a.seed}`)}>{a.title}</a>
                <span className="small muted">{ago(a.ts)}{a.new ? "" : ", gyakorlás"}</span>
                <span className={`status ${a.result === "alone" || a.result === "helped" ? "solved" : ""}`}>{RESULT[a.result]}</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}

export function ChallengePage({ cid, seed }: { cid: string; seed: string }) {
  const [view, setView] = useState<ChallengeView | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { setView(null); api.challenge(cid, seed).then(setView).catch((e) => setError((e as Error).message)); }, [cid, seed]);
  if (error) return <div className="error-box">{error}. <a {...linkProps("/osszetett")}>Vissza a feladatokhoz</a></div>;
  if (!view) return <div className="loading">Betöltés…</div>;
  return <Challenge view={view} onChange={setView} />;
}

type Notes = { parts: string; tools: string; signs: string };

/** The learner's plan and, at the end, their own words about it; kept next to the code. */
function useNotes(view: ChallengeView) {
  const [notes, setNotes] = useState<Notes>(() => {
    const empty = { parts: "", tools: "", signs: "" };
    try { return { ...empty, ...JSON.parse(view.plan || "{}") }; } catch { return empty; }
  });
  const saved = useRef(notes);
  useEffect(() => {
    if (notes === saved.current) return;
    const t = window.setTimeout(() => {
      saved.current = notes;
      api.saveCode(view.chapter, `terv-${view.item}`, JSON.stringify(notes)).catch(() => undefined);
    }, 600);
    return () => window.clearTimeout(t);
  }, [notes, view.chapter, view.item]);
  return { notes, set: (key: keyof Notes, value: string) => setNotes((n) => ({ ...n, [key]: value })) };
}

function Challenge({ view, onChange }: { view: ChallengeView; onChange: (v: ChallengeView) => void }) {
  const open = view.result === "open";
  const { notes, set } = useNotes(view);
  const right = view.trials.filter((t) => t.verdict === "right").length;
  const planned = right >= view.min_trials && notes.parts.trim() !== "" && notes.tools.trim() !== "";
  // once there is code or a plan, going back to an earlier step must not close the editor
  const [started, setStarted] = useState(!open || view.code !== null || planned);
  useEffect(() => { if (planned) setStarted(true); }, [planned]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const act = async (what: () => Promise<void>) => {
    setBusy(true);
    setError("");
    try { await what(); } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  const reload = async () => onChange(await api.challenge(view.id, view.seed));
  const reveal = () => {
    if (window.confirm("Megnézed a megoldást? Ez a feladat így nem számít megoldottnak.")) void act(async () => onChange(await api.revealChallenge(view.id, view.seed)));
  };
  return (
    <div className="dash situation challenge">
      <p className="small"><a {...linkProps("/osszetett")}>Összetett feladatok</a></p>
      <h1>{view.title}</h1>
      <div className="situation-task prose"><Blocks nodes={view.body.children ?? []} /></div>
      <div className="example-io">
        <div><div className="small muted">Ha a bemenet ez:</div><pre>{view.example.stdin}</pre></div>
        <div><div className="small muted">a program ezt írja ki:</div><pre>{view.example.output}</pre></div>
      </div>

      {open && <Trials view={view} right={right} reload={reload} />}
      {(open || notes.parts || notes.tools) && (
        <section className="challenge-step">
          <h2>{open ? "2. Hogyan fogsz hozzá?" : "A terved"}</h2>
          <label>
            <b>Milyen lépésekre bontod?</b>
            <span className="small muted">Soronként egy lépés, a saját szavaiddal. Olyan kicsi legyen, hogy külön ki tudd próbálni. A „ha …:”, „különben:”, „minden …:” kezdetű sorok alá beljebb írd a hozzájuk tartozó lépéseket, és a rajz is megmutatja.</span>
            <span className="plan-steps">
              <textarea className="steps" rows={6} maxLength={4000} value={notes.parts} readOnly={!open} onChange={(e) => set("parts", e.target.value)} />
              {notes.parts.trim() && <Flow source={notes.parts} lang="plan" />}
            </span>
          </label>
          <label>
            <b>Melyik lépéshez mit használsz, és miért azt?</b>
            <span className="small muted">Írd ide az ötleted akkor is, ha bizonytalan vagy benne. Menet közben átírhatod.</span>
            <textarea rows={3} maxLength={4000} value={notes.tools} readOnly={!open} onChange={(e) => set("tools", e.target.value)} />
          </label>
        </section>
      )}

      <section className="challenge-step">
        <h2>{open ? "3. Írd meg, és próbáld ki" : "A megoldásod"}</h2>
        {started ? (
          <Work view={view} right={right} busy={busy} act={act} reload={reload} />
        ) : (
          <p>
            A szerkesztő akkor nyílik meg, ha van {view.min_trials} jó próbaeseted, és mindkét kérdésre írtál valamit.{" "}
            <button className="btn quiet small" onClick={() => setStarted(true)}>Most terv nélkül kezdem</button>
          </p>
        )}
      </section>
      {error && <p className="small bad" role="alert">{error}</p>}

      {open && (
        <section className="challenge-step">
          <h2>Elakadtál?</h2>
          <Stuck />
          {view.help.map((h, k) => <aside className="box hint" key={k}><div className="box-head">{k + 1}. segítség</div><Blocks nodes={h.children ?? []} /></aside>)}
          <div className="btn-row">
            {view.hints < view.help_steps && <button className="btn" disabled={busy} onClick={() => act(async () => onChange(await api.challengeHint(view.id, view.seed)))}>Kérek segítséget ({view.hints + 1}/{view.help_steps})</button>}
            {(view.tries > 0 || view.hints === view.help_steps) && <button className="btn quiet" onClick={reveal} disabled={busy}>Megoldás megnézése</button>}
          </div>
          {view.hints < view.help_steps && <p className="small muted">{["Az első segítség csak kérdez.", "A második megmutatja, milyen részekre bontható.", "A harmadik az eszközöket is megnevezi."][view.hints]} Segítséggel megoldani is tanulás; az eredményednél ez látszani fog.</p>}
        </section>
      )}
      {view.review && <Review view={view} signs={notes.signs} setSigns={(v) => set("signs", v)} />}
    </div>
  );
}

const TRIAL: Record<TrialResult["verdict"], string> = {
  right: "Jól gondolod: erre a bemenetre ezt kell kiírnia.",
  wrong: "A feladat szerint erre a bemenetre nem ez a helyes kimenet. Olvasd el újra a szabályokat, és számold végig kézzel.",
  almost: "Csak a szóközökben, a sortörésekben vagy a kis- és nagybetűkben tér el. Igazítsd a példa alakjához.",
  undefined: "Erről a bemenetről a feladat nem mond semmit, vagy nem olyan alakú, mint a példa. Adj meg egy szabályosat.",
  example: "Ez a feladat saját példája. Találj ki egy másikat.",
};

/** Step one: an input of one's own, and the output one expects. Only someone who understood the task gets it right. */
function Trials({ view, right, reload }: { view: ChallengeView; right: number; reload: () => Promise<void> }) {
  const [stdin, setStdin] = useState("");
  const [expected, setExpected] = useState("");
  const [result, setResult] = useState<TrialResult | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const edit = (set: (v: string) => void) => (e: React.ChangeEvent<HTMLTextAreaElement>) => { set(e.target.value); setResult(null); };
  const send = async () => {
    setBusy(true);
    setError("");
    try {
      const r = await api.challengeTrial(view.id, view.seed, stdin, expected);
      setResult(r);
      if (r.verdict === "right") { setStdin(""); setExpected(""); }
      await reload();
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  return (
    <section className="challenge-step">
      <h2>1. Érted a feladatot?</h2>
      <p className="small">Találj ki legalább {view.min_trials} saját bemenetet, és írd mellé, mit kell rá kiírnia a programnak. Kód még nem kell hozzá. Keress olyat is, amelynél könnyű hibázni.</p>
      {right > 0 && (
        <ul className="trials">
          {view.trials.filter((t) => t.verdict === "right").map((t) => <li key={t.stdin}><pre>{t.stdin.trim() || "(üres sor)"}</pre><pre>{t.expected.trim()}</pre></li>)}
        </ul>
      )}
      <div className="trial-new">
        <label><span className="small">Bemenet</span><textarea rows={5} maxLength={4000} spellCheck={false} value={stdin} onChange={edit(setStdin)} /></label>
        <label><span className="small">Ezt kell kiírnia</span><textarea rows={5} maxLength={4000} spellCheck={false} value={expected} onChange={edit(setExpected)} /></label>
      </div>
      <button className="btn" onClick={send} disabled={busy || !expected.trim()}>Jól gondolom?</button>
      <div role="status">
        {result && <p className={`diagnosis ${result.verdict === "right" ? "good" : ""}`}>{TRIAL[result.verdict]}{result.verdict === "right" && (result.catches > 0 ? ` Ez a próba ${view.mistakes} gyakori hibából ${result.catches} esetben lebuktatná a hibás programot.` : " A gyakori hibák egyikét sem buktatná le: keress egy határesetet is.")}</p>}
      </div>
      {error && <p className="small bad" role="alert">{error}</p>}
    </section>
  );
}

function Work({ view, right, busy, act, reload }: { view: ChallengeView; right: number; busy: boolean; act: (what: () => Promise<void>) => Promise<void>; reload: () => Promise<void> }) {
  const [code, setCode] = useState(view.code ?? "");
  const [stdin, setStdin] = useState(view.example.stdin);
  const [run, setRun] = useState<RunResult | null>(null);
  const [own, setOwn] = useState<TrialRun[] | null>(null);
  const [result, setResult] = useState<SituationResult | null>(null);
  const saved = useRef(code);
  useEffect(() => {
    if (code === saved.current) return;
    const t = window.setTimeout(() => {
      saved.current = code;
      api.saveCode(view.chapter, view.item, code).catch(() => { saved.current = ""; });
    }, 600);
    return () => window.clearTimeout(t);
  }, [code, view.chapter, view.item]);
  const clear = () => { setRun(null); setOwn(null); setResult(null); };
  const save = async () => { saved.current = code; await api.saveCode(view.chapter, view.item, code); };
  const check = () => act(async () => {
    clear();
    await save(); // the comparison after the solution reads the saved program
    setResult(await api.checkChallenge(view.id, view.seed, code));
    await reload();
  });
  return (
    <div className="cell">
      <Editor value={code} onChange={setCode} label="A megoldásod" minLines={10} />
      {usesInput(code) && <StdinBox value={stdin} onChange={setStdin} />}
      <div className="cell-foot">
        <button className="btn" disabled={busy || !code.trim()} onClick={() => act(async () => { clear(); setRun(await api.run(code, { stdin })); })}><IconPlay /> Futtatás</button>
        {right > 0 && <button className="btn" disabled={busy || !code.trim()} onClick={() => act(async () => { clear(); setOwn(await api.challengeTrials(view.id, view.seed, code)); })}>Saját próbáim</button>}
        <button className="btn primary" disabled={busy || !code.trim()} onClick={check}><IconCheck /> {busy ? "Egy pillanat…" : "Ellenőrzés"}</button>
      </div>
      {run && <RunOutput result={run} />}
      {own && <OwnTrials rows={own} />}
      {result && <Verdict r={result} />}
    </div>
  );
}

export function OwnTrials({ rows }: { rows: TrialRun[] }) {
  const bad = rows.filter((r) => !r.passed);
  return (
    <div className="output" aria-live="polite">
      <span className={`verdict ${bad.length ? "bad" : "ok"}`}>{bad.length ? "✗" : "✓"} {rows.length} saját próbából {rows.length - bad.length} jó</span>
      {bad.map((r) => (
        <div key={r.stdin}>
          <div className="small muted">Bemenet</div><pre>{r.stdin.trim() || "(üres sor)"}</pre>
          {r.error ? <pre className="bad">{r.error.type}{r.error.line ? ` (${r.error.line}. sor)` : ""}: {r.error.message}</pre> : (
            <div className="compare">
              <div><div className="small muted">Kimenet</div><pre>{r.actual || "(üres)"}</pre></div>
              <div><div className="small muted">Amit vártál</div><pre>{r.expected}</pre></div>
            </div>
          )}
        </div>
      ))}
    </div>
  );
}

/** After the outcome: compare the two solutions, and see what one's own trials were worth. */
function Review({ view, signs, setSigns }: { view: ChallengeView; signs: string; setSigns: (v: string) => void }) {
  const r = view.review!;
  const caught = r.mistakes.filter((m) => m.caught).length;
  const tried = view.trials.some((t) => t.verdict === "right");
  return (
    <>
      <aside className="box solution">
        <div className="box-head">Egy lehetséges megoldás</div>
        <div className="cell" style={{ margin: "0 0 0.8rem" }}><CodeLines code={r.code} /></div>
        <Blocks nodes={r.why.children ?? []} />
        <p><b>Ebben a megoldásban:</b> {r.tools.join(", ")}.{view.result !== "revealed" && r.own_tools.length > 0 && <><br /><b>A tiédben:</b> {r.own_tools.join(", ")}.</>}</p>
        {view.result !== "revealed" && <p className="small muted">Ha a tiéd más, az nem hiba. Nézd meg, melyik olvasható könnyebben, és melyikben kevesebb a különleges eset.</p>}
      </aside>
      <section className="challenge-step">
        <h2>Mit fogtak volna meg a próbáid?</h2>
        <p>{tried ? `${r.mistakes.length} gyakori hibából ${caught} bukott volna le a saját próbaeseteiden.` : "Saját próbaeset nem készült. Ezeket a hibákat érdemes lett volna keresni:"}</p>
        <ul className="caught">
          {r.mistakes.map((m) => <li key={m.why} className={m.caught ? "ok" : ""}><span aria-hidden="true">{m.caught ? "✓" : "–"}</span> <span><span className="sr-only">{m.caught ? "Lebukott: " : "Nem bukott le: "}</span><Marked text={m.why} /></span></li>)}
        </ul>
      </section>
      <section className="challenge-step">
        <label>
          <b>Miről ismernéd fel legközelebb, hogy ez a gondolat kell?</b>
          <span className="small muted">Egy-két mondat, a mostani történet nélkül. Ezt viszed tovább, nem a kódot.</span>
          <textarea rows={3} maxLength={4000} value={signs} onChange={(e) => setSigns(e.target.value)} />
        </label>
      </section>
      <a className="btn" {...linkProps("/osszetett")}>Tovább a feladatokhoz</a>
    </>
  );
}
