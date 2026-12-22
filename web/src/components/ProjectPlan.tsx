import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api";
import { useChapter } from "../chapter";

type Field = "io" | "parts" | "tests" | "review";

/** The same three questions for every project: the habit is what the learner takes along. */
const QUESTIONS: { key: Field; ask: string; tip: string }[] = [
  { key: "io", ask: "Mit kap a program, és mit ír ki?", tip: "Írj le egy konkrét bemenetet és a hozzá tartozó kimenetet." },
  { key: "parts", ask: "Milyen lépésekre bontod?", tip: "Soronként egy lépés vagy függvény: mi a dolga, mit kap, mit ad tovább." },
  { key: "tests", ask: "Mivel próbálod ki?", tip: "Egy szokásos eset, egy határérték és egy hibás bemenet, mindegyikhez az eredmény, amit vársz." },
];

export interface Plan {
  text: Record<Field, string>;
  set: (key: Field, value: string) => void;
  ready: boolean;
}

/** The learner's plan, kept next to the project's code. */
export function usePlan(item: string | null): Plan {
  const { chapter } = useChapter();
  const [text, setText] = useState<Record<Field, string>>(() => {
    const empty = { io: "", parts: "", tests: "", review: "" };
    try {
      return { ...empty, ...JSON.parse((item && chapter.progress.code[item]) || "{}") };
    } catch {
      return empty;
    }
  });
  const timer = useRef<number>(0);
  const dirty = useRef(false);
  const [wasReady] = useState(() => QUESTIONS.every((q) => text[q.key].trim()));
  useEffect(() => {
    if (!item || !dirty.current) return;
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => void api.saveCode(chapter.id, item, JSON.stringify(text)).catch(() => undefined), 600);
  }, [text, item, chapter.id]);
  const set = useCallback((key: Field, value: string) => {
    dirty.current = true;
    setText((t) => ({ ...t, [key]: value }));
  }, []);
  return { text, set, ready: wasReady || QUESTIONS.every((q) => text[q.key].trim().length > 0) };
}

export function ProjectPlan({ plan, continues, skipped, onSkip }: { plan: Plan; continues: boolean; skipped: boolean; onSkip: () => void }) {
  const [open, setOpen] = useState(!skipped && !plan.ready);
  return (
    <details className="plan" open={open} onToggle={(e) => setOpen(e.currentTarget.open)}>
      <summary>A terved{plan.ready ? "" : " (még hiányos)"}</summary>
      <p className="small muted">Először döntsd el, mit építesz, és csak utána írj kódot. Pár szó is elég; menet közben átírhatod.</p>
      {QUESTIONS.map((q) => (
        <label key={q.key}>
          <b>{q.ask}</b>
          <span className="small muted">{q.tip}{q.key === "parts" && continues && " Mi marad meg az eddigi programból?"}</span>
          <textarea rows={3} maxLength={4000} value={plan.text[q.key]} onChange={(e) => plan.set(q.key, e.target.value)} />
        </label>
      ))}
      {!skipped && !plan.ready && (
        <p className="small muted">
          Ha mindhárom kérdésre írtál valamit, megnyílik a szerkesztő. <button className="btn quiet small" onClick={onSkip}>Most terv nélkül kezdem</button>
        </p>
      )}
    </details>
  );
}

/** After the program works: compare it with the plan. */
export function ProjectReview({ plan }: { plan: Plan }) {
  return (
    <div className="plan">
      <label>
        <b>Mi lett másképp, mint ahogy tervezted?</b>
        <span className="small muted">Mi hiányzott a tervből, és melyik részt írnád meg most másként? A következő projektnél ez segít a legtöbbet.</span>
        <textarea rows={3} maxLength={4000} value={plan.text.review} onChange={(e) => plan.set("review", e.target.value)} />
      </label>
    </div>
  );
}
