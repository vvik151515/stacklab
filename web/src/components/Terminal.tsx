import { useState } from "react";
import { capital } from "../labels";
import { params, useChapter } from "../chapter";
import type { AstNode } from "../types";
import { Inline } from "./Blocks";
import { explainLines, Level } from "./CodeCell";

const PROMPT = "> ";

/** A terminal session: the learner types the commands in their own terminal, so there is nothing to run here. */
export function Terminal({ node }: { node: AstNode }) {
  const { chapter, index } = useChapter();
  const p = params(node);
  const id = p.id ?? "";
  const lines = (node.text ?? "").replace(/\n$/, "").split("\n");
  const explain = explainLines(index.explains[id]);
  const [hot, setHot] = useState<[number, number]>([0, 0]);
  const [copied, setCopied] = useState(-1);
  const copy = async (k: number, command: string) => {
    await navigator.clipboard.writeText(command);
    setCopied(k);
  };
  return (
    <section className="cell terminal" id={id ? `kod-${id}` : undefined} aria-label={`${chapter.names[id] ?? "példa"}, terminál`}>
      <div className="cell-head">
        <span className="label"><b>{capital(chapter.names[id] ?? "példa")}</b>{p.level && <Level n={Number(p.level)} />} Terminál</span>
      </div>
      <pre className="code" tabIndex={0}>
        <code>
          {lines.map((l, k) => {
            const typed = l.startsWith(PROMPT);
            const lit = k + 1 >= hot[0] && k + 1 <= hot[1];
            return (
              <span key={k} className={`ln${typed ? " typed" : ""}${lit ? " current" : ""}`}>
                {typed ? <><span className="prompt">{PROMPT}</span>{l.slice(PROMPT.length)}</> : l}
                {typed && <button className="copy" onClick={() => copy(k, l.slice(PROMPT.length))} aria-label={`Másolás: ${l.slice(PROMPT.length)}`}>{copied === k ? "másolva" : "másolás"}</button>}
                {"\n"}
              </span>
            );
          })}
        </code>
      </pre>
      {explain.length > 0 && (
        <details className="reveal" style={{ margin: 0, padding: "0.5rem 1rem 0.3rem" }} open>
          <summary>Parancsonként</summary>
          <ol className="explain-list reveal-body">
            {explain.map((e, k) => (
              <li key={k} onMouseEnter={() => setHot([e.from, e.to])} onMouseLeave={() => setHot([0, 0])}>
                <span className="lines">{e.from ? (e.from === e.to ? `${e.from}.` : `${e.from}–${e.to}.`) : ""}</span>
                <span><Inline nodes={e.body} /></span>
              </li>
            ))}
          </ol>
        </details>
      )}
    </section>
  );
}
