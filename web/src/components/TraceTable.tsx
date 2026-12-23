import { useEffect, useRef, useState } from "react";
import { api } from "../api";
import { params, useChapter } from "../chapter";
import { IconCheck, IconStep } from "../icons";
import { capital, toExample } from "../labels";
import type { AstNode, TableResult, TraceResult } from "../types";
import { Blocks } from "./Blocks";
import { Tracer } from "./Tracer";

const MAX_ROWS = 14;

/** The learner plays the machine: the values after each time a line has run, checked against a real run (ADR 0033). */
export function TraceTable({ n }: { n: AstNode }) {
  const { chapter, index } = useChapter();
  const p = params(n);
  const id = p.id ?? "";
  const names = (p.watch ?? "").split(",").map((w) => w.trim());
  const given = p.first ? p.first.split("|").map((c) => c.trim()) : null;
  const empty = () => names.map(() => "");
  const [rows, setRows] = useState<string[][]>(() => {
    try {
      const saved = JSON.parse(chapter.progress.code[id] ?? "") as string[][];
      if (saved.every((r) => r.length === names.length)) return saved;
    } catch { /* nothing written yet */ }
    return given ? [given, empty()] : [empty()];
  });
  const [result, setResult] = useState<TableResult | null>(null);
  const [tries, setTries] = useState(0);
  const [busy, setBusy] = useState(false);
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const timer = useRef<number>(0);
  const dirty = useRef(false);
  const example = index.examples[p.for];
  const change = (next: string[][]) => { dirty.current = true; setRows(next); setResult(null); };
  useEffect(() => {
    if (!dirty.current) return;
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => void api.saveCode(chapter.id, id, JSON.stringify(rows)).catch(() => undefined), 600);
  }, [rows, chapter.id, id]);
  const check = async () => {
    setBusy(true);
    try { setResult(await api.checkTable(chapter.id, id, rows)); setTries(tries + 1); } finally { setBusy(false); }
  };
  const follow = async () => {
    if (trace) { setTrace(null); return; }
    setTrace(await api.trace(example.text ?? "", index.inputs[p.for] ?? "", { chapter: chapter.id, data: params(example).data, files: index.files[p.for] }));
  };
  const wrong = result?.cells.flat().filter((c) => !c).length ?? 0;
  const name = capital(chapter.names[id] ?? "követőtábla");
  return (
    <section className="trace-table" id={`tabla-${id}`} aria-label={name}>
      <div className="task-head">
        <h4>{name}</h4>
        <span className="small muted"><a href={`#kod-${p.for}`}>{toExample(chapter.names[p.for])}</a></span>
      </div>
      <Blocks nodes={n.children ?? []} />
      <div className="table-scroll">
        <table>
          <thead><tr><th scope="col"><span className="small">hányadszor</span></th>{names.map((w) => <th key={w} scope="col"><code>{w}</code></th>)}<th aria-hidden="true" /></tr></thead>
          <tbody>
            {rows.map((r, i) => (
              <tr key={i}>
                <th scope="row">{i + 1}.</th>
                {r.map((c, j) => given && i === 0 ? <td key={j} className="given"><code>{c}</code></td> : (
                  <td key={j} className={result ? (result.cells[i]?.[j] ? "ok" : "bad") : ""}>
                    <input value={c} spellCheck={false} maxLength={200} aria-label={`${i + 1}. sor, ${names[j]}`} aria-invalid={result ? !result.cells[i]?.[j] : undefined}
                      onChange={(e) => change(rows.map((x, k) => (k === i ? x.map((y, l) => (l === j ? e.target.value : y)) : x)))}
                      onKeyDown={(e) => { if (e.key === "Enter") void check(); }} />
                  </td>
                ))}
                <td>{i === rows.length - 1 && i > 0 && !(given && i === 1 && rows.length === 2) && <button className="btn quiet small" onClick={() => change(rows.slice(0, -1))} aria-label={`${i + 1}. sor törlése`}>törlés</button>}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="btn-row">
        <button className="btn" onClick={() => change([...rows, empty()])} disabled={rows.length >= MAX_ROWS}>Új sor</button>
        <button className="btn primary" onClick={check} disabled={busy}><IconCheck /> {busy ? "Ellenőrzés…" : "Ez az összes sor"}</button>
        {(trace || result?.done || tries >= 2) && <button className="btn quiet" onClick={follow}><IconStep /> {trace ? "Lépések bezárása" : "Nézd meg lépésenként"}</button>}
      </div>
      <div role="status">
        {result?.done && <p className="diagnosis good">Pontosan így futott le.</p>}
        {result && !result.done && wrong > 0 && result.count === "" && <p className="diagnosis">{wrong} érték még nem stimmel. A legelső hibásnál kezdd: a többi gyakran csak abból következik.</p>}
        {result?.count === "few" && <p className="diagnosis">Ami itt áll, az jó, de a program ekkor még nem végzett. Mi dönti el, hogy lesz-e még egy kör?</p>}
        {result?.count === "many" && <p className="diagnosis">Több sort írtál, ahányszor ez a sor lefut. Melyik értéknél áll meg a ciklus?</p>}
      </div>
      {trace && <Tracer code={example.text ?? ""} trace={trace} />}
    </section>
  );
}
