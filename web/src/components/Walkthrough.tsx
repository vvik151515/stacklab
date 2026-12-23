import { useEffect, useState } from "react";
import { params, textOf, useChapter } from "../chapter";
import { IconBack, IconPlay, IconStep } from "../icons";
import type { AstNode } from "../types";
import { Blocks, Inline } from "./Blocks";
import { Tracer } from "./Tracer";
import { api } from "../api";
import type { TraceResult } from "../types";

interface Step { title: AstNode[]; body: AstNode[]; fail: boolean }

/** Each item of the ordered list is a step; its bold start is the title. "✗" in the title marks a failing step. */
export function readSteps(n: AstNode): Step[] {
  const list = (n.children ?? []).find((c) => c.type === "ordered_list");
  return (list?.children ?? []).map((item) => {
    const [first, ...rest] = item.children ?? [];
    const inl = (first?.children ?? []).filter((c) => !(c.type === "text" && !c.text));
    const titleNode = inl[0]?.type === "strong" ? inl[0] : null;
    const title = titleNode ? titleNode.children ?? [] : inl;
    const tail = titleNode ? inl.slice(1) : [];
    const trimmed = tail.length && tail[0].type === "text" ? [{ ...tail[0], text: (tail[0].text ?? "").replace(/^[\s:.–-]+/, "") }, ...tail.slice(1)] : tail;
    return { title, body: [...(trimmed.length ? [{ type: "paragraph", children: trimmed }] : []), ...rest], fail: textOf({ type: "x", children: title }).includes("✗") };
  });
}

export function Walkthrough({ n, large = false }: { n: AstNode; large?: boolean }) {
  const p = params(n);
  if (p.kind === "trace") return <TraceWalk n={n} />;
  return <RequestWalk n={n} large={large} />;
}

function TraceWalk({ n }: { n: AstNode }) {
  const { index } = useChapter();
  const target = params(n).for ?? "";
  const code = index.examples[target]?.text ?? "";
  const [trace, setTrace] = useState<TraceResult | null>(null);
  return (
    <section className="viz" aria-label="Lépésenkénti végrehajtás">
      <div className="viz-head"><h4>Lépésenként: {target}</h4><span className="source run">valódi futás, rögzítve</span></div>
      {trace ? <Tracer code={code} trace={trace} /> : (
        <div className="viz-canvas"><button className="btn primary" onClick={async () => setTrace(await api.trace(code))}><IconPlay /> Végrehajtás rögzítése</button></div>
      )}
      <div className="viz-caption"><Blocks nodes={(n.children ?? []).filter((c) => c.type !== "ordered_list")} /></div>
    </section>
  );
}

function RequestWalk({ n, large }: { n: AstNode; large: boolean }) {
  const steps = readSteps(n);
  const [at, setAt] = useState(0);
  const [playing, setPlaying] = useState(false);
  const title = params(n).title ?? "Egy kérés útja";
  useEffect(() => {
    if (!playing) return;
    if (at >= steps.length - 1) return setPlaying(false);
    const t = window.setTimeout(() => setAt((a) => a + 1), 2600);
    return () => window.clearTimeout(t);
  }, [playing, at, steps.length]);
  const intro = (n.children ?? []).filter((c) => c.type !== "ordered_list");
  return (
    <section className="viz" aria-label={title} onKeyDown={(e) => { if (e.key === "ArrowRight") setAt((a) => Math.min(steps.length - 1, a + 1)); if (e.key === "ArrowLeft") setAt((a) => Math.max(0, a - 1)); }}>
      <div className="viz-head"><h4>{title}</h4><span className="source recorded">rögzített lépések</span></div>
      {intro.length > 0 && <div className="viz-caption" style={{ borderTop: 0 }}><Blocks nodes={intro} /></div>}
      <div className="viz-canvas">
        <ol className="flow" style={{ listStyle: "none", padding: 0, margin: 0 }}>
          {steps.map((s, k) => (
            // biome-ignore lint/a11y/useKeyWithClickEvents: the arrow keys step through them
            <li
              key={k}
              className={["flow-step", k === at ? "active" : "", k < at ? "done" : "", s.fail && k <= at ? "fail" : ""].join(" ")}
              onClick={() => setAt(k)}
              aria-current={k === at ? "step" : undefined}
            >
              <span className="n">{k + 1}</span>
              <div>
                <h5><Inline nodes={s.title} /></h5>
                {(k === at || large) && <div className="small" style={{ fontFamily: "var(--font-read)" }}><Blocks nodes={s.body} /></div>}
              </div>
            </li>
          ))}
        </ol>
      </div>
      <div className="scrub">
        <button className="btn quiet" onClick={() => setAt((a) => Math.max(0, a - 1))} disabled={at === 0} aria-label="Előző lépés"><IconBack /></button>
        <button className="btn" onClick={() => (at >= steps.length - 1 ? (setAt(0), setPlaying(true)) : setPlaying((p) => !p))}>
          <IconPlay /> {playing ? "Megállítás" : at >= steps.length - 1 ? "Újra" : "Lejátszás"}
        </button>
        <button className="btn quiet" onClick={() => setAt((a) => Math.min(steps.length - 1, a + 1))} disabled={at >= steps.length - 1} aria-label="Következő lépés"><IconStep /></button>
        <span className="pos" style={{ marginLeft: "auto" }}>{at + 1} / {steps.length}</span>
      </div>
    </section>
  );
}
