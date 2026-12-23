import { useMemo, useState } from "react";
import { questionTitle, toExample } from "../labels";
import { api } from "../api";
import { params, useChapter } from "../chapter";
import { head, norm } from "../predict";
import type { AstNode } from "../types";
import { Blocks, Inline } from "./Blocks";
import { LessonBox } from "./Mistakes";

interface Option { right: boolean; text: AstNode[]; why: AstNode[] }

/** Options are list items that start with "[x]" (right) or "[ ]" (wrong); the rest of the item explains it. */
export function readOptions(n: AstNode): { stem: AstNode[]; options: Option[] } {
  const kids = n.children ?? [];
  const listAt = kids.findIndex((c) => c.type === "bullet_list");
  if (listAt < 0) return { stem: kids, options: [] };
  const options = (kids[listAt].children ?? []).map((item) => {
    const [first, ...rest] = item.children ?? [];
    const inl = [...(first?.children ?? [])];
    const head = inl[0];
    const m = head?.type === "text" ? /^\[( |x|X)\]\s*/.exec(head.text ?? "") : null;
    if (m) inl[0] = { ...head, text: (head.text ?? "").slice(m[0].length) };
    const breakAt = inl.findIndex((x) => x.type === "softbreak" || x.type === "hardbreak");
    const text = breakAt >= 0 ? inl.slice(0, breakAt) : inl;
    const tail = breakAt >= 0 ? [{ type: "paragraph", children: inl.slice(breakAt + 1) }] : [];
    return { right: Boolean(m && m[1] !== " "), text, why: [...tail, ...rest] };
  });
  return { stem: [...kids.slice(0, listAt)], options };
}

/** The options in a random order, so their place says nothing. Answers are recorded by the original index. */
export function shuffled(count: number): number[] {
  const ks = Array.from({ length: count }, (_, k) => k);
  for (let k = ks.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [ks[k], ks[j]] = [ks[j], ks[k]]; }
  return ks;
}

/** With `review`, the answer goes to the spaced review, and there is no second try. */
export function Quiz({ n, review }: { n: AstNode; review?: { answer: (choice: number[], confidence: string | null) => Promise<void>; after: React.ReactNode; lesson?: string } }) {
  const { chapter, index, record, item, updateItem } = useChapter();
  const id = params(n).id ?? "";
  const solution = index.solutions[id];
  const { stem, options } = readOptions(n);
  const multi = options.filter((o) => o.right).length > 1;
  const [chosen, setChosen] = useState<Set<number>>(new Set());
  const [sure, setSure] = useState<"" | "biztos" | "tipp">("");
  const [done, setDone] = useState(false);
  const progress = item(id);

  const toggle = (k: number) => {
    if (done) return;
    setChosen((s) => {
      const next = new Set(multi ? s : []);
      if (s.has(k) && multi) next.delete(k);
      else next.add(k);
      return next;
    });
  };
  const correct = options.every((o, k) => o.right === chosen.has(k));
  // biome-ignore lint/correctness/useExhaustiveDependencies: a new order for a new question only
  const order = useMemo(() => shuffled(options.length), [n]);
  const submit = () => {
    setDone(true);
    if (review) { void review.answer([...chosen], sure || null); return; }
    record(id, "answer", { choice: [...chosen], correct, confidence: sure || null });
    updateItem(id, { attempts: (progress?.attempts ?? 0) + 1, solved: progress?.solved || correct });
  };

  const choose = params(n).kind === "choose";
  const title = review ? questionTitle("Ismétlő kérdés", choose) : questionTitle(chapter.names[id] ?? "Kérdés", choose);
  return (
    <section className="task" id={`kerdes-${id}`} aria-label={title}>
      <div className="task-head">
        <h4>{title}</h4>
        <span className="status">{multi ? "több jó válasz is lehet" : "egy jó válasz"}</span>
      </div>
      <div className="task-body">
        <Blocks nodes={stem} />
        <ul className="options" role={multi ? "group" : "radiogroup"}>
          {order.map((k) => {
            const o = options[k];
            const isChosen = chosen.has(k);
            const cls = [done && isChosen ? "chosen" : "", done && isChosen ? (o.right ? "right" : "wrong") : "", done && o.right ? "is-right" : ""].join(" ");
            return (
              <li key={k}>
                <label className={cls}>
                  <input type={multi ? "checkbox" : "radio"} name={`q-${id}`} checked={isChosen} onChange={() => toggle(k)} disabled={done} />
                  <span><Inline nodes={o.text} /></span>
                  {done && (isChosen || o.right) && o.why.length > 0 && (
                    <span className="option-why">
                      <b>{o.right ? "Helyes. " : "Nem helyes. "}</b>
                      <Blocks nodes={o.why} />
                    </span>
                  )}
                </label>
              </li>
            );
          })}
        </ul>
        {!done ? (
          <>
            <div className="self-rate" role="radiogroup" aria-label="Mennyire vagy biztos a válaszodban?">
              <span className="muted">Mennyire vagy biztos benne?</span>
              {(["biztos", "tipp"] as const).map((s) => (
                <button key={s} className="btn quiet" aria-pressed={sure === s} style={sure === s ? { color: "var(--petrol)", background: "var(--petrol-soft)" } : undefined} onClick={() => setSure(s)}>
                  {s === "biztos" ? "Biztos vagyok" : "Csak tippelek"}
                </button>
              ))}
            </div>
            <div className="btn-row" style={{ marginBottom: "0.8rem" }}>
              <button className="btn primary" onClick={submit} disabled={chosen.size === 0}>Válasz beküldése</button>
            </div>
          </>
        ) : (
          <div className="btn-row" style={{ marginBottom: "0.8rem" }}>
            <span className={`verdict ${correct ? "ok" : "bad"}`}>{correct ? "✓ Jó válasz" : "✗ Ez most nem talált"}</span>
            {correct && sure === "tipp" && <span className="small muted">Jó tipp volt; érdemes átnézni, miért ez a helyes.</span>}
            {!correct && sure === "biztos" && <span className="small muted">Ez egy tévhit nyoma lehet; olvasd el a magyarázatot.</span>}
            {!review && <button className="btn quiet" onClick={() => { setDone(false); setChosen(new Set()); setSure(""); }}>Újra</button>}
          </div>
        )}
        {done && solution && (
          <details className="reveal" open={!correct}>
            <summary>Részletes indoklás</summary>
            <div className="reveal-body"><Blocks nodes={solution.children ?? []} /></div>
          </details>
        )}
        {done && review?.lesson && correct && <p className="small">Amikor legutóbb elrontottad, ezt írtad magadnak: <q>{review.lesson}</q></p>}
        {done && !correct && <LessonBox chapter={chapter.id} item={id} initial={review?.lesson} />}
        {done && review?.after}
      </div>
    </section>
  );
}

/** Asks for a prediction before the learner runs the example. */
export function Prediction({ n }: { n: AstNode }) {
  const { chapter, index, record } = useChapter();
  const p = params(n);
  const target = p.for ?? "";
  const expected = index.outputs[target];
  const [guess, setGuess] = useState("");
  const [actual, setActual] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const code = index.examples[target]?.text ?? "";

  const reveal = async () => {
    setBusy(true);
    try {
      const r = await api.run(code, { chapter: chapter.id, data: params(index.examples[target] ?? { type: "x" }).data, stdin: index.inputs[target], files: index.files[target] });
      const out = head(r.exit_code === 0 ? r.stdout : r.stderr.trim().split("\n").pop() ?? "", p.lines);
      setActual(out);
      const correct = norm(out) === norm(guess) || (expected !== undefined && norm(head(expected, p.lines)) === norm(guess));
      record(p.id ?? `pred-${target}`, "answer", { kind: "prediction", for: target, guess, correct });
    } finally {
      setBusy(false);
    }
  };
  const right = actual !== null && norm(actual) === norm(guess);
  return (
    <section className="task predict" aria-label="Jóslás">
      <div className="task-head"><h4>Mielőtt futtatod</h4><span className="status">{toExample(chapter.names[target])}</span></div>
      <div className="task-body">
        <Blocks nodes={n.children ?? []} />
        <label className="small muted" htmlFor={`guess-${target}`}>A te jóslásod: mit ír ki a program?</label>
        <textarea id={`guess-${target}`} value={guess} onChange={(e) => setGuess(e.target.value)} disabled={actual !== null} spellCheck={false} />
        <div className="btn-row" style={{ margin: "0.6rem 0 0.9rem" }}>
          {actual === null ? (
            <button className="btn primary" onClick={reveal} disabled={busy || guess.trim() === ""}>{busy ? "Fut…" : "Futtasd, és nézzük"}</button>
          ) : (
            <>
              <span className={`verdict ${right ? "ok" : "bad"}`}>{right ? "✓ Pontosan ezt írja ki" : "✗ Mást ír ki"}</span>
              <button className="btn quiet" onClick={() => { setActual(null); }}>Új jóslás</button>
            </>
          )}
        </div>
        {actual !== null && !right && (
          <div className="compare" style={{ marginBottom: "1rem" }}>
            <div><div className="small muted">Jóslás</div><pre>{guess}</pre></div>
            <div><div className="small muted">Valódi kimenet</div><pre>{actual}</pre></div>
          </div>
        )}
      </div>
    </section>
  );
}
