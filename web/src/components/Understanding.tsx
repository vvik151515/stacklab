import { useCallback, useEffect, useMemo, useState } from "react";
import { api } from "../api";
import { params } from "../chapter";
import { linkProps, navigate } from "../router";
import type { Assessment, AstNode, Chapter, MasterySide } from "../types";
import { Blocks, Inline } from "./Blocks";
import { readOptions, shuffled } from "./Quiz";
import { inDays } from "./Review";

const LEVEL: Record<MasterySide["level"], string> = {
  mastered: "elsajátítva",
  progressing: "halad",
  weak: "gyenge",
  "no-evidence": "még nincs adat",
};
const CLARITY: Record<string, string> = { clear: "érthető", partly: "részben érthető", unclear: "nem érthető" };

export function useAssessment(cid: string) {
  const [data, setData] = useState<Assessment | null>(null);
  const reload = useCallback(() => { api.assessment(cid).then(setData).catch(() => setData(null)); }, [cid]);
  useEffect(() => { reload(); }, [reload]);
  return { data, reload };
}

function checkNodes(body: AstNode, ids: string[]): AstNode[] {
  const found: Record<string, AstNode> = {};
  const walk = (n: AstNode) => {
    if (n.type === "directive" && n.attrs?.name === "check" && ids.includes(params(n).id ?? "")) found[params(n).id ?? ""] = n;
    else (n.children ?? []).forEach(walk);
  };
  walk(body);
  return ids.filter((i) => found[i]).map((i) => found[i]);
}

/** Pre-test (before reading, no feedback) or post-test (after, with results): the chapter's own check questions. */
export function ChapterTest({ chapter, phase, assessment, onDone }: { chapter: Chapter; phase: "pre" | "post"; assessment: Assessment; onDone: () => void }) {
  const t = assessment.tests;
  const nodes = useMemo(() => checkNodes(chapter.body, t.items), [chapter.body, t.items]);
  const orders = useMemo(() => Object.fromEntries(nodes.map((n) => [params(n).id ?? "", shuffled(readOptions(n).options.length)])), [nodes]);
  const [open, setOpen] = useState(false);
  const [skipped, setSkipped] = useState(t.skipped);
  const [answers, setAnswers] = useState<Record<string, number[]>>({});
  const [result, setResult] = useState<{ right: number; total: number; results: Record<string, boolean> } | null>(null);
  const [error, setError] = useState("");
  const score = phase === "pre" ? t.pre : t.post;
  if (nodes.length === 0) return null;

  if (phase === "pre" && (score?.done || skipped) && !result) {
    return score?.done ? (
      <p className="small muted test-note">Előteszt: {score.right} / {t.items.length} jó válasz. A fejezet végén az utóteszt ugyanezekkel a kérdésekkel mutatja, mennyit haladtál.</p>
    ) : null;
  }

  const submit = async () => {
    try {
      const r = await api.takeTest(chapter.id, phase, answers);
      setResult(r);
      setOpen(false);
      onDone();
    } catch (e) {
      setError((e as Error).message);
    }
  };
  const all = nodes.every((n) => (answers[params(n).id ?? ""] ?? []).length > 0);
  const title = phase === "pre" ? "Előteszt" : "Utóteszt";

  return (
    <section className="chapter-test" aria-labelledby={`teszt-${phase}`}>
      <h2 id={`teszt-${phase}`}>{title}</h2>
      {result ? (
        <TestResult phase={phase} result={result} assessment={assessment} nodes={nodes} />
      ) : score?.done ? (
        <TestResult phase={phase} result={null} assessment={assessment} nodes={nodes} />
      ) : !open ? (
        <>
          <p className="muted">
            {phase === "pre"
              ? `Mielőtt elolvasod a fejezetet: ${nodes.length} kérdés az anyagából. Most még nem kell tudnod a választ, a tipp is jó. Visszajelzést most nem kapsz, mert a fejezet végén ugyanezekkel a kérdésekkel mérjük, mennyit haladtál.`
              : `${nodes.length} kérdés, ugyanazok, mint az előtesztben és a fejezet ellenőrző kérdései. Az eredmény az előteszttel összevetve mutatja a haladást; a tudásszintedet nem emeli, mert a válaszok magyarázatát már láttad. A beküldés után látod, melyik sikerült${t.pre?.done ? ", és mennyit változott az eredményed az előteszthez képest" : ""}.`}
          </p>
          <div className="btn-row">
            <button className="btn primary" onClick={() => setOpen(true)}>{title} kitöltése</button>
            {phase === "pre" && <button className="btn quiet" onClick={() => { setSkipped(true); api.event(chapter.id, "pretest", "skip").catch(() => undefined); }}>Kihagyom</button>}
          </div>
        </>
      ) : (
        <form onSubmit={(e) => { e.preventDefault(); submit(); }}>
          <ol className="test-items">
            {nodes.map((n) => {
              const id = params(n).id ?? "";
              const { stem, options } = readOptions(n);
              const multi = options.filter((o) => o.right).length > 1;
              const chosen = answers[id] ?? [];
              const pick = (k: number) => setAnswers((a) => ({ ...a, [id]: multi ? (chosen.includes(k) ? chosen.filter((x) => x !== k) : [...chosen, k]) : [k] }));
              return (
                <li key={id}>
                  <Blocks nodes={stem} />
                  {multi && <p className="small muted">Több jó válasz is lehet.</p>}
                  <ul className="options">
                    {orders[id].map((k) => (
                      <li key={k}>
                        <label>
                          <input type={multi ? "checkbox" : "radio"} name={`${phase}-${id}`} checked={chosen.includes(k)} onChange={() => pick(k)} />
                          <span><Inline nodes={options[k].text} /></span>
                        </label>
                      </li>
                    ))}
                  </ul>
                </li>
              );
            })}
          </ol>
          <div className="btn-row">
            <button className="btn primary" type="submit" disabled={!all}>Beküldés</button>
            {!all && <span className="small muted">Minden kérdésre válassz egyet (a tipp is jó).</span>}
            {error && <span className="small" style={{ color: "var(--red)" }}>{error}</span>}
          </div>
        </form>
      )}
    </section>
  );
}

function TestResult({ phase, result, assessment, nodes }: { phase: "pre" | "post"; result: { right: number; total: number; results: Record<string, boolean> } | null; assessment: Assessment; nodes: AstNode[] }) {
  const t = assessment.tests;
  const right = result?.right ?? (phase === "pre" ? t.pre?.right : t.post?.right) ?? 0;
  const total = result?.total ?? t.items.length;
  if (phase === "pre") {
    return <p>Elmentve: {right} / {total} jó válasz. Hogy melyik volt jó, a fejezet végén, az utóteszt után látod.</p>;
  }
  const pre = t.pre?.done ? t.pre.right : null;
  return (
    <>
      <p>
        <b>{right} / {total} jó válasz.</b>{" "}
        {pre !== null && <>Az előtesztben {pre} / {total} volt{t.gain?.normalized != null ? `; a lehetséges javulásból ${Math.round(t.gain.normalized * 100)}% valósult meg` : ""}.</>}
      </p>
      {result && (
        <ul className="test-results small">
          {nodes.map((n) => {
            const id = params(n).id ?? "";
            const ok = result.results[id];
            return (
              <li key={id}>
                <span style={{ color: ok ? "var(--green)" : "var(--red)" }}>{ok ? "✓" : "✗"}</span>{" "}
                <a href={`#kerdes-${id}`}>{readOptions(n).stem.map((s) => textFirst(s)).join(" ").slice(0, 90)}</a>
              </li>
            );
          })}
        </ul>
      )}
      <p className="small muted">A magyarázatot a fejezet ellenőrző kérdéseinél találod; a hibás válaszokat érdemes ott újra megnézni.</p>
      <p>Hogy használni is tudod-e, amit tanultál, azt egy olyan feladat mutatja meg, amelyet még nem láttál. <a {...linkProps("/helyzetek")}>Oldj meg egy új helyzetet</a></p>
    </>
  );
}

function textFirst(n: AstNode): string {
  if (n.type === "text" || n.type === "inline_code") return n.text ?? "";
  if (n.type === "code") return "";
  return (n.children ?? []).map(textFirst).join("");
}

function Meter({ side, label }: { side: MasterySide; label: string }) {
  const pct = Math.round(side.p * 100);
  return (
    <div className={`meter m-${side.level}`} title={`${label}: ${side.n} megfigyelés, ebből ${side.right} jó`}>
      <span className="meter-label">{label}</span>
      <span className="meter-bar" aria-hidden="true"><span style={{ width: side.n ? `${pct}%` : 0 }} /></span>
      <span className="meter-text">{side.n ? `${LEVEL[side.level]} (${pct}%)` : LEVEL["no-evidence"]}</span>
    </div>
  );
}

/** Did the knowledge stay? Only a success weeks after the first one can tell (ADR 0031). */
function Lasting({ l }: { l: NonNullable<Assessment["objectives"][number]["lasting"]> }) {
  const text = l.done ? "igen: hetekkel később is ment"
      : inDays(l.due!) === "ma" ? "most mérhető: kérj hozzá egy helyzetet"
        : `${inDays(l.due!)} mérhető, egy újabb helyzettel`;
  return (
    <div className={`meter m-${l.done ? "mastered" : "no-evidence"}`}>
      <span className="meter-label">Tartós?</span>
      <span className="meter-text meter-wide">{text}</span>
    </div>
  );
}

/** What is still missing from the objective, and where to go for it. Nothing is said before the first answer. */
function Missing({ o, chapter }: { o: Assessment["objectives"][number]; chapter: string }) {
  const [error, setError] = useState("");
  if (o.missing.length === 0 || o.theory.n + o.practice.n + o.transfer.n === 0) return null;
  const needs = (m: (typeof o.missing)[number]) => o.missing.includes(m);
  const draw = () => api.drawSituation(`${chapter}.${o.id}`).then((d) => { navigate(`/helyzetek/${d.situation}/${d.seed}`); window.scrollTo(0, 0); }).catch((e) => setError((e as Error).message));
  return (
    <div className="missing small">
      <p>Ami még hiányzik az elsajátításhoz:</p>
      <ul>
        {needs("theory") && <li>{o.theory.n ? <>néhány jó válasz fejből, későbbi napokon, az <a {...linkProps("/ismetles")}>ismétlésben</a></> : "válasz a fejezet ide tartozó ellenőrző kérdéseire"}</li>}
        {needs("practice") && <li>több önállóan megoldott feladat; egy ismert helyzet új adatokkal is jó</li>}
        {needs("situation") && <li>egy olyan helyzet megoldása, amelyet még nem láttál</li>}
        {needs("repair") && <li>egy helyzet elsőre nem sikerült: oldj meg egy másikat, amelyet még nem láttál, vagy egy ismertet új adatokkal{o.repair_from ? ` (az utóbbi ${inDays(o.repair_from) === "ma" ? "már ma is számít" : `${inDays(o.repair_from)} számít először`})` : ""}</li>}
        {needs("writing") && <li>egy önállóan megírt, működő program: ez a cél írást is ígér, a kérdések és a kódolvasás ezt nem mutatják meg</li>}
        {needs("own-work") && <li>egy elvégzett munka a saját mappádban, mert ez a cél munkamódszerről szól, és azt egyetlen függvény nem mutatja meg: {o.own_work!.items.map((id, k) => <span key={id}>{k > 0 && " vagy "}<a href={`#feladat-${id}`}>{id.startsWith("pj-") ? "a fejezet projektje" : "a fejezet önálló feladata"}</a></span>)}. Ha a megoldást már láttad, legalább három nappal később, új mappában elölről elkészítve számít</li>}
      </ul>
      {o.transfer.items.length > 0 && o.missing.some((m) => m !== "theory" && m !== "own-work") && <button className="btn small" onClick={draw}>Kérek hozzá egy helyzetet</button>}
      {error && <p role="alert" style={{ color: "var(--red)" }}>{error}</p>}
    </div>
  );
}

/** How well each objective is mastered, theory and practice apart, and what each section shows. */
export function UnderstandingPanel({ cid, assessment, onOpen }: { cid: string; assessment: Assessment | null; onOpen: () => void }) {
  if (!assessment) return null;
  const a = assessment;
  const mastered = a.objectives.filter((o) => o.status === "mastered").length;
  return (
    <details className="reveal understanding" onToggle={(e) => { if ((e.target as HTMLDetailsElement).open) onOpen(); }}>
      <summary>Megértés: {mastered} / {a.objectives.length} cél elsajátítva</summary>
      <div className="reveal-body">
        <ul className="mastery-list">
          {a.objectives.map((o) => (
            <li key={o.id}>
              <p>{o.text}</p>
              <Meter side={o.theory} label="Megértés" />
              <Meter side={o.practice} label="Ismert feladat" />
              {o.transfer.items.length > 0 && <Meter side={o.transfer} label="Új helyzet" />}
              {o.lasting && <Lasting l={o.lasting} />}
              <Missing o={o} chapter={cid} />
            </li>
          ))}
        </ul>
        <h3>Részenként</h3>
        <table className="section-table small">
          <thead><tr><th>Rész</th><th>Kipróbált példa</th><th>Jóslás elsőre</th><th>A te értékelésed</th></tr></thead>
          <tbody>
            {a.sections.map((s) => (
              <tr key={s.id}>
                <td><a href={`#${s.id}`}>{s.title}</a></td>
                <td>{s.examples ? `${s.tried} / ${s.examples}` : "–"}</td>
                <td>{s.predictions ? `${s.predicted_right} / ${s.predictions}` : "–"}</td>
                <td>{s.clarity ? CLARITY[s.clarity] ?? s.clarity : "–"}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <details className="reveal">
          <summary>Hogyan számolja a StackLab?</summary>
          <div className="reveal-body small">
            <p>Egy feladatot meg lehet oldani azért is, mert emlékszel rá. Ezért négy dolgot nézünk külön:</p>
            <ul>
              <li><b>Megértés:</b> a kérdések, a jóslások és az eszközválasztás. Azt mutatja, tudod-e, mi miért történik.</li>
              <li><b>Ismert feladat:</b> a fejezet feladatai, és egy már látott helyzet új adatokkal. Itt a megjegyzett minta is segíthet.</li>
              <li><b>Új helyzet:</b> olyan feladat, amelyet még nem láttál. Itt neked kell felismerned, mire van szükség.</li>
              <li><b>Tartós:</b> egy helyzet legalább {a.model.lasting_days} nappal az első önálló megoldásod után. Ha lehet, más történettel kapod.</li>
            </ul>
            <p>Azt, hogy valaki megjegyzett vagy megértett valamit, program nem látja közvetlenül. Annyit tud megmondani, hogy a tudásod melyik fajta feladaton mutatkozott meg.</p>
            <p>Egy kérdésnél csak az első válasz számít, szakaszonként egyszer: az előtesztben és olvasás közben. Az utóteszt a haladást méri, a becslést nem változtatja, mert a kérdések magyarázatát addigra láttad. A visszajelzés utáni újrapróbálkozás már a magyarázatot méri, nem a tudást. Egy feladat akkor számít sikeresnek, ha az ellenőrzés a megoldás megnézése előtt átment. Egy cél akkor elsajátított, ha a hozzá tartozó helyzetek közül legalább egyet, amelyet még nem láttál, megoldottál. Ha egy helyzet elsőre nem sikerült, azzal nem zárul le az út: legalább három nappal a megoldás megnézése után, új adatokkal megoldva pótolhatod. Amelyik cél írást is ígér, ahhoz egy önállóan megírt program is kell; annak megjóslása, hogy mit ír ki egy kész program, magában nem elég hozzá. Amelyik cél munkamódszert ígér (például áttekinthető Git-előzményeket vagy hibanaplót), ahhoz egy saját mappában elvégzett, ellenőrzött feladat is kell; a lépésenként vezetett feladat nem elég hozzá. A megoldás megnézése után a munkát újra el kell készíteni: ugyanannak a mappának az ismételt ellenőrzése nem számít.</p>
            <p>A becslés a Bayes-féle tudáskövetés (Bayesian Knowledge Tracing): kezdetben {Math.round(a.model.p_init * 100)}%, minden alkalom után {Math.round(a.model.p_learn * 100)}% eséllyel tanulod meg, a tudás ellenére {Math.round(a.model.p_slip * 100)}% eséllyel hibázol, és a tipp esélye a válaszlehetőségek számából jön. {Math.round(a.model.mastered * 100)}% fölött számít elsajátítottnak. Mesterséges intelligencia nem vesz részt benne; minden szám a saját válaszaidból, ezen a gépen készül.</p>
          </div>
        </details>
      </div>
    </details>
  );
}
