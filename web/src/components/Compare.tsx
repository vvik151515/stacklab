import { useState } from "react";
import { params, useChapter } from "../chapter";
import { CodeLines } from "../highlight";
import { capital, VIEWPOINTS, viewpoint } from "../labels";
import type { AstNode } from "../types";
import { Blocks, Inline } from "./Blocks";

const SIDES = ["A", "B", "egyforma"];

/** Two programs that both work, next to each other. The reader judges first, and then sees what speaks for which (ADR 0037). */
export function Compare({ n }: { n: AstNode }) {
  const { chapter, index } = useChapter();
  const [picked, setPicked] = useState<Record<string, string>>({});
  const p = params(n);
  const names = (p.names ?? "").split("|").map((x) => x.trim());
  const kids = n.children ?? [];
  const at = kids.findIndex((k) => k.type === "bullet_list");
  const rows = (kids[at]?.children ?? []).map(viewpoint);
  const all = rows.every((r) => picked[r.name]);
  return (
    <section className="sidebyside" id={`osszehasonlitas-${p.id}`} aria-label="Két működő program">
      <div className="task-head"><h4>Két működő program</h4></div>
      <div className="sidebyside-pair">
        {(p.of ?? "").split(/\s+/).map((id, k) => (
          <div key={id} className="sidebyside-side">
            <div className="sidebyside-name"><b>{SIDES[k]}</b> <span>{names[k]}</span> <a href={`#kod-${id}`}>{chapter.names[id] ?? "a példa"}</a></div>
            <CodeLines code={index.examples[id]?.text ?? ""} />
          </div>
        ))}
      </div>
      <Blocks nodes={kids.slice(0, at)} />
      <div className="sidebyside-rows">
        {rows.map((r) => (
          <div key={r.name} className="sidebyside-row">
            <div className="sidebyside-ask" id={`${p.id}-${r.name}`}><b>{capital(r.name)}</b> <span>{VIEWPOINTS[r.name]}</span></div>
            <div className="sidebyside-pick" role="group" aria-labelledby={`${p.id}-${r.name}`}>
              {SIDES.map((s) => <button key={s} className="btn small" aria-pressed={picked[r.name] === s} onClick={() => setPicked((old) => ({ ...old, [r.name]: s }))}>{s}</button>)}
            </div>
            <div role="status" className="sidebyside-why">
              {picked[r.name] && <p><b>{picked[r.name] === r.side ? "Mi is így döntöttünk." : r.side === "egyforma" ? "Szerintünk nincs nagy különbség." : `Mi a ${r.side} mellett döntöttünk.`}</b> <Inline nodes={r.why} /></p>}
            </div>
          </div>
        ))}
      </div>
      {all && <div className="sidebyside-end"><Blocks nodes={kids.slice(at + 1)} /></div>}
    </section>
  );
}
