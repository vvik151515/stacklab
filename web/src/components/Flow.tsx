import { type ReactNode, useMemo } from "react";
import { branches, flowOf, type FlowNode } from "../flow";
import type { Mark } from "../labels";

interface Props {
  source: string;
  lang?: "python" | "plan";
  marks?: Map<number, Mark>;
  current?: number;
  onLine?: (line: number | null) => void;
}

const MAX_LINES = 45;

/** A program worth drawing: it decides or repeats, and still fits on a page. */
export const drawable = (code: string): boolean => code.split("\n").length <= MAX_LINES && branches(flowOf(code, "python"));

/** The flowchart of a program or of a plan. With the marks of a recorded run it shows which way the program went. */
export function Flow({ source, lang = "python", marks, current, onLine }: Props) {
  const nodes = useMemo(() => flowOf(source, lang), [source, lang]);
  if (nodes.length === 0) return null;
  const look = (line: number) => [marks?.get(line)?.state ?? "", current === line ? "current" : ""].join(" ").trim();
  const over = (line: number) => ({ onMouseEnter: () => onLine?.(line), onMouseLeave: () => onLine?.(null) });

  const draw = (list: FlowNode[]): ReactNode[] => list.map((n, k) => box(n, k)); // plain functions: a new component on every render would lose the pointer
  const box = (n: FlowNode, k: number): ReactNode => {
    if (n.kind === "step") return <div key={k} className={`fl-node ${look(n.line)}`}><div className={`fl-step ${n.stops ? "stops" : ""}`} {...over(n.line)}>{n.text}</div></div>;
    if (n.kind === "choice")
      return (
        <div key={k} className={`fl-node ${look(n.line)}`}>
          <div className="fl-q" {...over(n.line)}><span>{n.text}?</span></div>
          <div className="fl-arms">
            <div className={`fl-arm ${marks?.get(n.line)?.test === true ? "taken" : ""}`}><b>igen</b><div className="fl-seq">{draw(n.yes)}</div></div>
            <div className={`fl-arm ${marks?.get(n.line)?.test === false ? "taken" : ""}`}><b>nem</b><div className="fl-seq">{draw(n.no)}</div></div>
          </div>
        </div>
      );
    return (
      <div key={k} className={`fl-node ${look(n.line)}`}>
        <div className={`fl-box ${n.kind}`}>
          <div className="fl-head" {...over(n.line)}>{n.text}</div>
          <div className="fl-seq">{draw(n.body)}</div>
          {n.kind === "loop" && <div className="fl-back"><span aria-hidden="true">↺</span> vissza az elejére, amíg van tennivaló</div>}
        </div>
      </div>
    );
  };
  return (
    <div className="flow" role="group" aria-label="Folyamatábra" tabIndex={0}>
      <div className="fl-seq top">
        <div className="fl-node"><div className="fl-end">kezdés</div></div>
        {draw(nodes)}
        <div className="fl-node"><div className="fl-end">vége</div></div>
      </div>
    </div>
  );
}
