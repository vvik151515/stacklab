import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api";
import { useChapter } from "../chapter";
import { asComments } from "../flow";
import type { CaseResult, OwnCase, TrialShape } from "../types";
import { Flow } from "./Flow";

interface PlanText { io: string; parts: string; tests: string; review: string; cases: OwnCase[] }

export interface Plan {
  text: PlanText;
  set: <K extends keyof PlanText>(key: K, value: PlanText[K]) => void;
  ready: boolean;
}

/** The learner's plan, kept next to the program's code. */
export function usePlan(item: string | null, shape: TrialShape | undefined): Plan {
  const { chapter } = useChapter();
  const [text, setText] = useState<PlanText>(() => {
    const empty: PlanText = { io: "", parts: "", tests: "", review: "", cases: [] };
    try {
      return { ...empty, ...JSON.parse((item && chapter.progress.code[item]) || "{}") };
    } catch {
      return empty;
    }
  });
  const whole = Boolean(text.io.trim() && text.parts.trim() && (shape ? text.cases.length > 0 || text.tests.trim() : text.tests.trim()));
  const timer = useRef<number>(0);
  const dirty = useRef(false);
  const [wasReady] = useState(whole);
  useEffect(() => {
    if (!item || !dirty.current) return;
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => void api.saveCode(chapter.id, item, JSON.stringify(text)).catch(() => undefined), 600);
  }, [text, item, chapter.id]);
  const set = useCallback(<K extends keyof PlanText>(key: K, value: PlanText[K]) => {
    dirty.current = true;
    setText((t) => ({ ...t, [key]: value }));
  }, []);
  return { text, set, ready: wasReady || whole };
}

interface Props { id: string; plan: Plan; shape: TrialShape | undefined; continues: boolean; skipped: boolean; onSkip: () => void; onSteps: (comments: string) => void }

/** From the task to an algorithm, before any code: understand it, make test cases, then write the steps (ADR 0032). */
export function ProjectPlan({ id, plan, shape, continues, skipped, onSkip, onSteps }: Props) {
  const [open, setOpen] = useState(!skipped && !plan.ready);
  const t = plan.text;
  return (
    <details className="plan" open={open} onToggle={(e) => setOpen(e.currentTarget.open)}>
      <summary>A terved{plan.ready ? "" : " (még hiányos)"}</summary>
      <p className="small muted">Először döntsd el, mit csinál a program, és csak utána írj kódot. Pár szó is elég; menet közben átírhatod.</p>
      <Stuck />
      <label>
        <b>1. Mit kérnek? Mondd el a saját szavaiddal.</b>
        <span className="small muted">Mit kap a program, mit ír ki, és milyen szabály köti össze a kettőt? Van, amit a feladat nem mond ki?</span>
        <textarea rows={3} maxLength={4000} value={t.io} onChange={(e) => plan.set("io", e.target.value)} />
      </label>
      {shape ? (
        <Cases id={id} shape={shape} cases={t.cases} set={(c) => plan.set("cases", c)} />
      ) : (
        <label>
          <b>2. Mivel próbálod ki?</b>
          <span className="small muted">Egy szokásos eset, egy határérték és egy hibás bemenet, mindegyikhez az eredmény, amit vársz.</span>
          <textarea rows={3} maxLength={4000} value={t.tests} onChange={(e) => plan.set("tests", e.target.value)} />
        </label>
      )}
      {/* biome-ignore lint/a11y/noLabelWithoutControl: the text area is further inside */}
      <label>
        <b>3. Milyen lépésekből áll?</b>
        <span className="small muted">
          Soronként egy lépés, magyarul. Ami csak bizonyos esetben történik, az elé írd: „ha …:”, a párja: „különben:”. Ami ismétlődik, az elé: „minden …:” vagy „amíg …:”. Az alájuk tartozó lépéseket kezdd beljebb; a rajz azonnal követi.
          {continues && " Mi marad meg az eddigi programból?"}
        </span>
        <span className="plan-steps">
          <StepsBox value={t.parts} onChange={(v) => plan.set("parts", v)} />
          {t.parts.trim() && <Flow source={t.parts} lang="plan" />}
        </span>
      </label>
      {t.parts.trim() && <button className="btn quiet small" onClick={() => onSteps(asComments(t.parts))}>A lépéseim megjegyzésként a szerkesztőbe</button>}
      {!skipped && !plan.ready && (
        <p className="small muted">
          Ha mindhárom részhez írtál valamit, megnyílik a szerkesztő. <button className="btn quiet small" onClick={onSkip}>Most terv nélkül kezdem</button>
        </p>
      )}
    </details>
  );
}

/** A text box in which Enter keeps the indentation and Tab makes it deeper, as in the code editor. */
function StepsBox({ value, onChange }: { value: string; onChange: (v: string) => void }) {
  const box = useRef<HTMLTextAreaElement>(null);
  const insert = (text: string) => {
    const el = box.current!;
    const at = el.selectionStart + text.length;
    onChange(value.slice(0, el.selectionStart) + text + value.slice(el.selectionEnd));
    requestAnimationFrame(() => el.setSelectionRange(at, at));
  };
  const onKey = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    const line = value.slice(0, e.currentTarget.selectionStart).split("\n").pop() ?? "";
    if (e.key === "Enter") {
      e.preventDefault();
      insert(`\n${/^\s*/.exec(line)![0]}${line.trimEnd().endsWith(":") ? "    " : ""}`);
    } else if (e.key === "Tab" && !e.shiftKey && !line.trim()) { // elsewhere Tab leaves the box, so the keyboard is never trapped
      e.preventDefault();
      insert("    ");
    }
  };
  return <textarea ref={box} className="steps" rows={7} maxLength={4000} spellCheck={false} value={value} onChange={(e) => onChange(e.target.value)} onKeyDown={onKey} />;
}

const VERDICT: Record<CaseResult["verdict"], string> = {
  right: "Jól gondolod: erre ennek kell kijönnie.",
  almost: "A számok rendben vannak, a többi nem egészen. Nézd meg a feladatban, pontosan hogyan kell kinéznie; a szöveget egy visszaadott értéknél idézőjelbe tedd.",
  wrong: "A feladat szerint erre nem ez a helyes kimenet. Olvasd el újra a szabályt, és számold végig kézzel.",
  undefined: "Erről az esetről a feladat nem mond semmit. Adj meg egy olyat, amelyre van szabály.",
  example: "Ezek a kiinduló kód értékei. Találj ki másikat.",
};

/** Test cases of one's own. Whoever can say the output for a new input has understood the task. */
function Cases({ id, shape, cases, set, alone = false }: { id: string; shape: TrialShape; cases: OwnCase[]; set: (c: OwnCase[]) => void; alone?: boolean }) {
  const { chapter } = useChapter();
  const names = Object.keys(shape.values);
  const call = shape.call?.[0];
  const empty: OwnCase = {
    stdin: "", call: "", values: Object.fromEntries(names.map((n) => [n, ""])), expected: "",
    ...(shape.files && { files: Object.fromEntries(shape.files.map((f) => [f.name, f.text])), written: {} }),
  };
  const [now, setNow] = useState<OwnCase>(empty);
  const [result, setResult] = useState<CaseResult | null>(null);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const edit = (c: Partial<OwnCase>) => { setNow({ ...now, ...c }); setResult(null); setError(""); };
  const send = async () => {
    setBusy(true);
    setError("");
    try {
      const r = await api.planTrial(chapter.id, id, now);
      setResult(r);
      if (r.verdict === "right") { set([...cases, { ...now, catches: r.catches, unsaid: r.unsaid }]); setNow(empty); }
    } catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  };
  return (
    <div className="plan-cases">
      {!alone && <b>2. Találj ki próbaeseteket.</b>}
      <span className="small muted">{call ? "Írj egy hívást, és mellé azt az értéket, amelyet vissza kell adnia." : shape.files ? "Írd át a bemenetet, és mellé azt, aminek erre történnie kell." : `${shape.stdin ? "Írj egy bemenetet" : "Adj más értékeket a változóknak"}, és mellé azt, amit a programnak erre ki kell írnia.`} Kód még nem kell hozzá, papíron is kiszámolhatod. Legyen köztük olyan is, amelynél könnyű tévedni.</span>
      {cases.length > 0 && (
        <ul className="trials">
          {cases.map((c, k) => (
            <li key={k}><pre>{caseText(c)}</pre><pre>{outcomeText(c)}</pre><button className="btn quiet small" aria-label={`${k + 1}. próbaeset törlése`} onClick={() => set(cases.filter((_, j) => j !== k))}>törlés</button></li>
          ))}
        </ul>
      )}
      {shape.files ? <FileCase shape={shape} now={now} edit={edit} /> : <div className="trial-new">
        {call ? (
          <label><span className="small">Hívás</span><textarea rows={2} maxLength={1000} spellCheck={false} placeholder={`${call}(…)`} value={now.call} onChange={(e) => edit({ call: e.target.value })} /></label>
        ) : shape.stdin ? (
          <label><span className="small">Bemenet, soronként egy válasz</span><textarea rows={3} maxLength={4000} spellCheck={false} value={now.stdin} onChange={(e) => edit({ stdin: e.target.value })} /></label>
        ) : (
          <div className="case-values">
            {names.map((n) => <label key={n}><code>{n}</code><input value={now.values[n] ?? ""} placeholder={`pl. ${shape.values[n]}`} onChange={(e) => edit({ values: { ...now.values, [n]: e.target.value } })} /></label>)}
          </div>
        )}
        <label><span className="small">{call ? "Ezt kell visszaadnia" : "Ezt kell kiírnia"}</span><textarea rows={call ? 2 : 3} maxLength={4000} spellCheck={false} value={now.expected} onChange={(e) => edit({ expected: e.target.value })} /></label>
      </div>}
      <button className="btn small" onClick={send} disabled={busy || ![now.expected, ...Object.values(now.written ?? {})].some((t) => t.trim())}>Jól gondolom?</button>
      <div role="status">
        {result && <p className={`diagnosis ${result.verdict === "right" ? "good" : ""}`}>{result.off?.length ? `Még nem egyezik: ${result.off.map(partName).join(", ")}. ` : ""}{VERDICT[result.verdict]}{result.verdict === "right" && worth(result)}{result.unsaid?.length ? ` Erre az esetre más is történik, amiről nem írtál: ${result.unsaid.map(partName).join(", ")}. Azzal együtt az eset többet mond.` : ""}</p>}
        {error && <p className="diagnosis">{error}</p>}
      </div>
    </div>
  );
}

const worth = (r: CaseResult) =>
  r.mistakes === 0 ? "" : r.catches === 0 ? " A gyakori hibák egyikét sem venné észre. Hol vált át a szabály? Egy ottani érték többet mond." : ` Ez az eset ${r.mistakes} gyakori hibából ${r.catches} hibát leleplezne.`;

const partName = (part: string) => part || "képernyő";
const block = ([name, text]: [string, string | null]) => (text === null ? `${name}: nincs ott` : `${name}:\n${text.trim() || "(üres)"}`);
const outcomeText = (c: OwnCase): string =>
  [c.expected.trim(), ...Object.entries(c.written ?? {}).filter(([, t]) => t.trim()).map(block)].filter(Boolean).join("\n\n");

/** A case of a task with files: what lies in the folder, and what the program must leave there (ADR 0033, 0035).
 *  A file the program writes may lie there already from an earlier run. */
function FileCase({ shape, now, edit }: { shape: TrialShape; now: OwnCase; edit: (c: Partial<OwnCase>) => void }) {
  const rows = (text: string) => Math.min(9, Math.max(2, text.split("\n").length));
  const inFolder = [...shape.files!.map((f) => ({ name: f.name, text: f.text })), ...shape.writes!.filter((w) => !shape.files!.some((f) => f.name === w)).map((name) => ({ name, text: "" }))];
  const put = (name: string, text: string | null) => edit({ files: { ...now.files, [name]: text } });
  return (
    <div className="trial-new">
      <div>
        {shape.stdin && <label className="case-file"><span className="small">Bemenet, soronként egy válasz</span><textarea rows={2} maxLength={4000} spellCheck={false} value={now.stdin} onChange={(e) => edit({ stdin: e.target.value })} /></label>}
        <b className="small">Ami a mappában van</b>
        {inFolder.map((f) => {
          const text = now.files?.[f.name] ?? null;
          return (
            <div key={f.name} className="case-file">
              <span className="files-head">
                <b className="file-name">{f.name}</b>
                <label className="small"><input type="checkbox" checked={text === null} onChange={(e) => put(f.name, e.target.checked ? null : f.text)} /> nincs ott</label>
              </span>
              {text !== null && <textarea aria-label={`${f.name} tartalma a próbaesetben`} rows={rows(text)} maxLength={4000} wrap="off" spellCheck={false} value={text} onChange={(e) => put(f.name, e.target.value)} />}
            </div>
          );
        })}
      </div>
      <div>
        <b className="small">Aminek történnie kell</b>
        <label className="case-file"><span className="small">A képernyőn, a leállás üzenetével</span><textarea rows={rows(now.expected)} maxLength={4000} wrap="off" spellCheck={false} value={now.expected} onChange={(e) => edit({ expected: e.target.value })} /></label>
        {shape.writes!.map((name) => (
          <label key={name} className="case-file">
            <span className="small"><b className="file-name">{name}</b> a futás végén</span>
            <textarea rows={rows(now.written?.[name] ?? "")} maxLength={4000} wrap="off" spellCheck={false} value={now.written?.[name] ?? ""} onChange={(e) => edit({ written: { ...now.written, [name]: e.target.value } })} />
          </label>
        ))}
        <p className="small muted">{shape.writes!.length > 0 && "Ha egy fájl nem jön létre vagy nem változik, hagyd üresen a mezőjét."}{shape.own_words && " Ahol a feladat a te szavaidat kéri, ott a sor kettőspont előtti része számít."}</p>
      </div>
    </div>
  );
}

export const caseText = (c: OwnCase): string => c.files ? [c.stdin.trim(), ...Object.entries(c.files).map(block)].filter(Boolean).join("\n\n") : c.call || c.stdin.trim() || Object.entries(c.values).filter(([, v]) => v !== "").map(([k, v]) => `${k} = ${v}`).join("\n") || "(üres sor)";

/** Before a smaller task: one's own example with its result, checked without any code (ADR 0033). */
export function Understood({ id, plan, shape }: { id: string; plan: Plan; shape: TrialShape }) {
  const n = plan.text.cases.length;
  return (
    <details className="plan">
      <summary>Jól értem a feladatot?{n > 0 && ` (${n} saját példa)`}</summary>
      <Cases id={id} shape={shape} cases={plan.text.cases} set={(c) => plan.set("cases", c)} alone />
    </details>
  );
}

/** First moves for an empty page. The same ones each time: this is what the learner takes along. */
export function Stuck() {
  return (
    <details className="stuck">
      <summary>Nem tudom, hogyan kezdjem</summary>
      <ol>
        <li>Válassz egyetlen konkrét esetet, és oldd meg kézzel, papíron. Írd le, mit csináltál egymás után: ezek a lépéseid.</li>
        <li>Mi volt adott, és mi lett az eredmény? Az adottakból lesznek az első változók, az eredményt írja ki az utolsó sor.</li>
        <li>Melyik lépés függött egy kérdéstől? Az lesz „ha”. Melyiket csináltad többször? Az lesz „minden” vagy „amíg”.</li>
        <li>Írj előbb olyan programot, amely csak ezt az egy esetet oldja meg. Futtasd, és csak utána bővítsd a következővel.</li>
        <li>Ha egy lépés túl nagy, tedd fel ugyanezeket a kérdéseket csak arra az egyre.</li>
      </ol>
    </details>
  );
}

/** After the program works: compare it with the plan. */
export function ProjectReview({ plan }: { plan: Plan }) {
  return (
    <div className="plan">
      <label>
        <b>Mi lett másképp, mint ahogy tervezted?</b>
        <span className="small muted">Mi hiányzott a tervből, és melyik részt írnád meg most másként? A következő feladatnál ez segít a legtöbbet.</span>
        <textarea rows={3} maxLength={4000} value={plan.text.review} onChange={(e) => plan.set("review", e.target.value)} />
      </label>
    </div>
  );
}
