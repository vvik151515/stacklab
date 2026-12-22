import { useCallback, useEffect, useState } from "react";
import { chapterLabel, theChapter } from "../labels";
import { api } from "../api";
import { ChapterContext, params } from "../chapter";
import { linkProps, navigate } from "../router";
import type { ReviewPlan, ReviewResult } from "../types";
import { Quiz } from "./Quiz";
import { Rebuild } from "./Rebuild";
import { collect, useChapterData } from "./useChapterData";

/** "holnap", "3 nap múlva": when an objective comes back. */
export function inDays(iso: string): string {
  const [y, m, d] = iso.split("-").map(Number);
  const now = new Date();
  const days = Math.round((Date.UTC(y, m - 1, d) - Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())) / 86_400_000);
  return days <= 0 ? "ma" : days === 1 ? "holnap" : `${days} nap múlva`;
}

/** The spaced review of today: learned objectives come back after growing gaps (ADR 0019). */
export function Review() {
  const [plan, setPlan] = useState<ReviewPlan | null>(null);
  const [after, setAfter] = useState<ReviewPlan | null>(null); // the state once the questions are answered
  const [at, setAt] = useState(0);
  const [right, setRight] = useState(0);
  const [error, setError] = useState("");
  const load = useCallback(() => {
    setAt(0);
    setAfter(null);
    setRight(0);
    api.review().then(setPlan).catch((e) => setError((e as Error).message));
  }, []);
  useEffect(load, [load]);
  if (error) return <div className="error-box">Az ismétlés nem tölthető be: {error}</div>;
  if (!plan) return <div className="loading">Betöltés…</div>;

  const total = plan.questions.length;
  const q = plan.questions[at];
  const known = plan.boxes.reduce((a, b) => a + b, 0);
  const now = after ?? plan;
  const left = now.waiting;
  const next = () => {
    if (at + 1 === total) api.review().then(setAfter).catch(() => undefined);
    setAt(at + 1);
  };
  const practise = () =>
    api.drawSituation(now.practice?.objective)
      .then((d) => navigate(`/helyzetek/${d.situation}/${d.seed}`))
      .catch((e) => setError((e as Error).message));

  return (
    <div className="dash review">
      <header>
        <h1>Ismétlés</h1>
        <p className="dash-lede">Amit megtanultál, egyre ritkábban kerül elő újra. Próbáld a választ fejből megadni, a fejezet megnyitása nélkül.</p>
      </header>
      {known === 0 ? (
        <p>Itt azok a célok jelennek meg, amelyekről egy már gyakorolt fejezetben kérdésre válaszoltál vagy feladatot oldottál meg. Az első ismétlés a rákövetkező napon esedékes.</p>
      ) : q ? (
        <>
          <p className="small muted" aria-live="polite">{at + 1} / {total} kérdés, {chapterLabel(q.number)}{q.missed ? "; ezt legutóbb elrontottad" : ""}</p>
          <ReviewQuestion key={`${q.chapter}-${q.item}`} q={q} last={at + 1 === total} onAnswer={(ok) => setRight((r) => r + (ok ? 1 : 0))} onNext={next} />
        </>
      ) : (
        <>
          {total > 0 ? (
            <p><b>{right} / {total} jó válasz.</b> {right < total && "Amelyik nem sikerült, holnap újra előkerül."}</p>
          ) : (
            <p>Ma nincs esedékes kérdés.{plan.next && ` A következő ismétlés: ${inDays(plan.next)}.`}</p>
          )}
          {after && left > 0 && (
            <p>Még {left} kérdés esedékes. Holnap is ráér. <button className="btn quiet" onClick={load}>Folytatom most</button></p>
          )}
          {now.practice && (
            <section className="pack" aria-labelledby="gyakorlat">
              <h2 id="gyakorlat">Egy feladat is jár hozzá</h2>
              {now.open ? (
                <p>Van egy félbehagyott helyzeted, előbb azt fejezd be: <a {...linkProps(`/helyzetek/${now.open.situation}/${now.open.seed}`)}>{now.open.title}</a> Utána innen kérhetsz ismétlő feladatot.</p>
              ) : (
                <>
                  <p>{theChapter(now.practice.number, true)} egyik céljához: {now.practice.text.replace(/\.$/, "")}. Ezt nem kérdéssel, hanem egy rövid programmal ismétled.</p>
                  <button className="btn primary" onClick={practise}>Kérem a feladatot</button>
                </>
              )}
            </section>
          )}
          {now.rebuild && <Rebuild key={`${now.rebuild.chapter}-${now.rebuild.item}`} r={now.rebuild} />}
        </>
      )}
      {!q && <p><a {...linkProps("/hibaim")}>Hibáim</a>: mit rontottál el eddig, mi volt az oka, és mi vár még javításra.</p>}
      {known > 0 && !q && <Boxes plan={now} />}
    </div>
  );
}

function ReviewQuestion({ q, last, onAnswer, onNext }: { q: ReviewPlan["questions"][number]; last: boolean; onAnswer: (ok: boolean) => void; onNext: () => void }) {
  const { ctx, error } = useChapterData(q.chapter);
  const [result, setResult] = useState<ReviewResult | null>(null);
  const [failed, setFailed] = useState("");
  if (error) return <div className="error-box">A kérdés nem tölthető be: {error}</div>;
  if (!ctx) return <div className="loading">Betöltés…</div>;
  const node = collect(ctx.chapter.body, (n) => n.type === "directive" && n.attrs?.name === "check" && params(n).id === q.item)[0];
  const answer = async (choice: number[], confidence: string | null) => {
    try {
      const r = await api.answerReview(q.chapter, q.item, choice, confidence);
      setResult(r);
      onAnswer(r.correct);
    } catch (e) {
      setFailed((e as Error).message);
    }
  };
  const after = (
    <div className="review-after">
      {failed && <p className="small" style={{ color: "var(--red)" }}>A válasz nem mentődött el: {failed}</p>}
      {result?.due && <p className="small muted">Legközelebb {inDays(result.due)} kerül elő.{!result.correct && <> Az ide tartozó rész: <a {...linkProps(`/olvaso/${q.chapter}${q.section ? `#${q.section}` : ""}`)}>{chapterLabel(q.number)}</a>.</>}</p>}
      {(result || failed) && <button className="btn primary" onClick={onNext}>{last ? "Befejezés" : "Következő kérdés"}</button>}
    </div>
  );
  return (
    <ChapterContext.Provider value={ctx}>
      {node && <Quiz n={node} review={{ answer, after, lesson: q.lesson }} />}
    </ChapterContext.Provider>
  );
}

/** How many objectives wait in each box, and how long a box waits. */
function Boxes({ plan }: { plan: ReviewPlan }) {
  return (
    <section className="pack" aria-labelledby="dobozok">
      <h2 id="dobozok">Hol tartanak a céljaid?</h2>
      <p className="muted small">Jó válasz után egy cél eggyel hosszabb várakozási időt kap, hibás válasz után újra az első helyre kerül. Az elmélet és a gyakorlat külön számít.</p>
      <table className="boxes">
        <thead><tr><th scope="col">Ennyi nap után tér vissza</th>{plan.intervals.map((d) => <td key={d}>{d}</td>)}</tr></thead>
        <tbody><tr><th scope="row">Célok száma</th>{plan.boxes.map((n, k) => <td key={k} className={n ? "" : "muted"}>{n}</td>)}</tr></tbody>
      </table>
    </section>
  );
}
