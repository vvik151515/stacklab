import { type ReactNode, useCallback, useEffect, useState } from "react";
import { api } from "../api";
import { linkProps } from "../router";
import type { Chapter, Feedback, FeedbackIn } from "../types";

// The learner's own assessment (ADR 0014): clarity, usability and difficulty, per section.
// It stays in the learner database on this computer and is never an approval of correctness.

export const CLARITY: [string, string][] = [["clear", "Érthető"], ["partly", "Részben"], ["unclear", "Nem érthető"]];
export const DIFFICULTY: [string, string][] = [["easy", "Könnyű"], ["right", "Megfelelő"], ["hard", "Nehéz"]];
export const PROBLEMS: [string, string][] = [
  ["prerequisite", "Hiányzott hozzá valami, amit korábban nem tanultam"],
  ["too-fast", "Túl gyors vagy túl tömör"],
  ["examples", "Kevés vagy nem elég világos példa"],
  ["task", "Nem volt egyértelmű, mit kell csinálni"],
  ["app", "Az alkalmazás használata nehézkes volt"],
  ["suspect-error", "Hibát gyanítok a szövegben vagy a kódban"],
];
const label = (list: [string, string][], key: string | null) => list.find(([k]) => k === key)?.[1];

export function useFeedback(chapter: string) {
  const [entries, setEntries] = useState<Record<string, Feedback>>({});
  useEffect(() => {
    api.feedback(chapter).then((r) => setEntries(r.sections)).catch(() => setEntries({}));
  }, [chapter]);
  const save = useCallback(
    async (body: Omit<FeedbackIn, "chapter">) => {
      const row = await api.saveFeedback({ ...body, chapter });
      setEntries((old) => ({ ...old, [row.section]: { ...row, saves: (old[row.section]?.saves ?? 0) + 1 } }));
      return row;
    },
    [chapter],
  );
  return { entries, save };
}

type Save = (body: Omit<FeedbackIn, "chapter">) => Promise<Feedback>;

export function SectionFeedback({ section, title, entry, save, whole = false }: { section: string; title: string; entry?: Feedback; save: Save; whole?: boolean }) {
  const [open, setOpen] = useState(false);
  const [difficulty, setDifficulty] = useState<string | null>(entry?.difficulty ?? null);
  const [problems, setProblems] = useState<string[]>(entry?.problems ?? []);
  const [note, setNote] = useState(entry?.note ?? "");
  const [status, setStatus] = useState("");

  // biome-ignore lint/correctness/useExhaustiveDependencies: a new save is what replaces the draft, not a new object
  useEffect(() => {
    setDifficulty(entry?.difficulty ?? null);
    setProblems(entry?.problems ?? []);
    setNote(entry?.note ?? "");
  }, [entry?.ts]);

  const send = async (patch: Partial<FeedbackIn>) => {
    setStatus("Mentés…");
    try {
      await save({ section, title, clarity: entry?.clarity ?? null, difficulty, problems, note, ...patch });
      setStatus("Elmentve.");
    } catch (e) {
      setStatus(`Nem sikerült menteni: ${(e as Error).message}`);
    }
  };

  const id = `fb-${section}`;
  const dirty =
    (difficulty ?? null) !== (entry?.difficulty ?? null) ||
    [...problems].sort().join() !== [...(entry?.problems ?? [])].sort().join() ||
    note.trim() !== (entry?.note ?? "");
  return (
    <aside className={`feedback${whole ? " whole" : ""}`} aria-labelledby={`${id}-q`}>
      <div className="feedback-row">
        <span id={`${id}-q`} className="feedback-q">{whole ? "Hogy ment a fejezet egésze?" : "Hogy ment ez a rész?"}</span>
        <span className="seg" role="group" aria-label="Érthetőség">
          {CLARITY.map(([k, text]) => (
            <button key={k} aria-pressed={entry?.clarity === k} onClick={() => send({ clarity: entry?.clarity === k ? null : k })}>{text}</button>
          ))}
        </span>
        <button className="btn quiet feedback-more" aria-expanded={open} aria-controls={`${id}-more`} onClick={() => setOpen(!open)}>
          {open ? "Kevesebb" : entry && (entry.difficulty || entry.problems.length || entry.note) ? "Részletek (kitöltve)" : "Részletek"}
        </button>
        <span className="small muted feedback-status" role="status">
          {dirty ? "Nem mentett változás" : status || (entry ? `${entry.outdated ? "A fejezet azóta változott. " : ""}Utoljára: ${entry.ts.slice(0, 10)}` : "")}
        </span>
      </div>
      {open && (
        <div className="feedback-more-body" id={`${id}-more`}>
          <div className="feedback-field">
            <span className="small">Nehézség</span>
            <span className="seg" role="group" aria-label="Nehézség">
              {DIFFICULTY.map(([k, text]) => (
                <button key={k} aria-pressed={difficulty === k} onClick={() => setDifficulty(difficulty === k ? null : k)}>{text}</button>
              ))}
            </span>
          </div>
          <fieldset className="feedback-field">
            <legend className="small">Mi okozott gondot? (több is lehet)</legend>
            {PROBLEMS.map(([k, text]) => (
              <label key={k} className="feedback-check">
                <input type="checkbox" checked={problems.includes(k)} onChange={(e) => setProblems(e.target.checked ? [...problems, k] : problems.filter((p) => p !== k))} />
                {text}
              </label>
            ))}
          </fieldset>
          <label className="feedback-field feedback-note">
            <span className="small">Megjegyzés (nem kötelező): hol akadtál el, mi segítene?</span>
            <textarea value={note} maxLength={4000} rows={3} onChange={(e) => setNote(e.target.value)} />
          </label>
          <div className="btn-row">
            <button className="btn primary" onClick={() => send({})} disabled={entry ? !dirty : !difficulty && problems.length === 0 && !note.trim()}>Értékelés mentése</button>
            <span className="small muted">Csak ezen a gépen tárolódik, a tanulói adataid között.</span>
          </div>
        </div>
      )}
    </aside>
  );
}

const STATE_TEXT: Record<string, string> = {
  done: "rendben",
  failed: "hibát talált",
  stale: "a fejezet azóta változott, újra kell futtatni",
  missing: "még nem futott",
  in_progress: "még nincs",
};

export function VerificationPanel({ chapter, assessed, sections, children }: { chapter: Chapter; assessed: number; sections: number; children?: ReactNode }) {
  const v = chapter.verification;
  if (!v) return null;
  const ind = v.independent;
  const rows: { name: string; state: string; text: string; what: string }[] = [
    {
      name: "Automatikus ellenőrzés",
      state: v.automatic.state,
      text: v.automatic.state === "done" ? `${v.automatic.examples[0]}/${v.automatic.examples[1]} példa egyezik, ${v.automatic.standard[0]}/${v.automatic.standard[1]} szempont rendben` : STATE_TEXT[v.automatic.state] ?? v.automatic.state,
      what: "A gép lefuttatja a példákat és a feladatok ellenőrzését, és megnézi, hogy minden kötelező elem megvan-e.",
    },
    {
      name: "Hivatalos forrásokkal alátámasztva",
      state: v.sources.state,
      text: v.sources.state === "done" ? `${v.sources.claims} állítás; ${v.sources.offline} kivonat a telepített dokumentációból, ${v.sources.web} webes${v.sources.live.checked ? `. Az élő oldalakkal összevetve ${v.sources.live.checked}: ${v.sources.live.total} idézetből ${v.sources.live.found} a helyén` : ""}` : STATE_TEXT[v.sources.state] ?? v.sources.state,
      what: "A kiemelt szakmai állításokhoz hivatalos forrás szó szerinti kivonata vagy egy futtatás tartozik. A magyarázó szöveg többi részét ez nem igazolja.",
    },
    {
      name: "Független szakmai felülvizsgálat",
      state: ind.state === "done" ? "done" : ind.state === "in_progress" ? "open" : ind.state,
      text: ind.latest ? `${ind.latest.date}: ${ind.latest.verdict === "approved" ? "jóváhagyva" : "javítást kér"}${ind.state === "stale" ? " (a fejezet azóta változott)" : ""}` : "még nincs: a fejezet szakmailag nincs jóváhagyva",
      what: "Egy témához értő ember, aki nem írta a fejezetet. Ezt sem a gép, sem a tanuló nem pótolja.",
    },
    {
      name: "A te értékelésed",
      state: assessed > 0 ? "own" : "open",
      text: `${assessed} / ${sections} rész értékelve`,
      what: "Érthetőség, használhatóság, nehézség: minden rész végén megadhatod. Nem szakmai jóváhagyás.",
    },
  ];
  return (
    <details className="reveal verification">
      <summary>Ellenőrzöttség: {rows.map((r) => <span key={r.name} className={`vdot v-${r.state}`} title={`${r.name}: ${r.text}`} />)}</summary>
      <dl className="reveal-body verification-list">
        {rows.map((r) => (
          <div key={r.name}>
            <dt><span className={`vdot v-${r.state}`} aria-hidden="true" /> {r.name}</dt>
            <dd>
              <b>{r.text}</b><br /><span className="muted">{r.what}</span>
              {r.name === "Automatikus ellenőrzés" && children && (
                <details className="reveal"><summary>Szempontonként</summary><div className="reveal-body">{children}</div></details>
              )}
            </dd>
          </div>
        ))}
      </dl>
    </details>
  );
}

export function FeedbackOverview() {
  const [data, setData] = useState<{ sections: Feedback[]; text: string } | null>(null);
  const [copied, setCopied] = useState("");
  useEffect(() => { api.feedbackAll().then(setData).catch(() => setData(null)); }, []);
  if (!data || data.sections.length === 0) {
    return (
      <section className="pack feedback-overview" aria-labelledby="fb-overview">
        <h2 id="fb-overview">A te értékeléseid</h2>
        <p className="muted small">Minden rész végén értékelheted, mennyire volt érthető és nehéz. Az értékelések itt gyűlnek össze, és csak ezen a gépen tárolódnak.</p>
      </section>
    );
  }
  const issues = data.sections.filter((s) => s.clarity === "unclear" || s.clarity === "partly" || s.difficulty === "hard" || s.problems.length > 0);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(data.text);
      setCopied("Kimásolva: beillesztheted egy üzenetbe.");
    } catch {
      setCopied("A vágólap nem érhető el; jelöld ki a lenti szöveget, és másold ki kézzel.");
    }
  };
  return (
    <section className="pack feedback-overview" aria-labelledby="fb-overview">
      <h2 id="fb-overview">A te értékeléseid</h2>
      <p className="muted small">{data.sections.length} rész értékelve, ebből {issues.length} jelez nehézséget. Csak ezen a gépen tárolódnak; ha meg akarod osztani őket, másold ki az összefoglalót.</p>
      {issues.length > 0 && (
        <ul className="feedback-issues">
          {issues.map((s) => (
            <li key={`${s.chapter}-${s.section}`}>
              <a {...linkProps(`/olvaso/${s.chapter}${s.section === "fejezet" ? "" : `#${s.section}`}`)}>{s.chapter}: {s.title}</a>
              <span className="small muted"> {[label(CLARITY, s.clarity), label(DIFFICULTY, s.difficulty)].filter(Boolean).join(", ")}{s.problems.length ? `; ${s.problems.length} gond` : ""}{s.outdated ? "; a fejezet azóta változott" : ""}</span>
            </li>
          ))}
        </ul>
      )}
      <div className="btn-row">
        <button className="btn" onClick={copy}>Összefoglaló másolása</button>
        <span className="small muted" role="status">{copied}</span>
      </div>
      <details className="reveal">
        <summary>Az összefoglaló szövege</summary>
        <pre className="reveal-body feedback-text">{data.text}</pre>
      </details>
    </section>
  );
}
