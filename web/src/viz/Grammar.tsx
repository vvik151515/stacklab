import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Result {
  source: { kind: string; label: string };
  rules: { name: string; body: string; comment: string }[];
  parts: { name: string; text: string }[];
  ok: boolean;
  error: string | null;
  good?: string;
  bad?: string;
  wanted?: string[];
}

const seen = (s: string) => s.replaceAll(" ", "␣");

/** A small grammar and a text: which rule took which characters, or how far the text got and what should have come. */
export function Grammar({ data, id }: VizProps) {
  const samples = (data.samples as string[]) ?? [];
  const [rules, setRules] = useState(((data.rules as string[]) ?? []).join("\n"));
  const [text, setText] = useState(samples[0] ?? "");
  const { data: r } = useViz<Result>("grammar", { rules, text });
  const colour = (name: string) => `gr-${(r?.rules.findIndex((x) => x.name === name) ?? 0) % 5}`;
  const used = new Set(r?.parts.map((p) => p.name));

  return (
    <>
      <VizHead title={String(data.title ?? "Megfelel a nyelvtannak?")} source={r?.source} />
      <div className="viz-canvas">
        {r && !r.error && (
          <dl className="gr-rules">
            {r.rules.map((x, i) => (
              <div key={x.name} className={used.has(x.name) ? "used" : ""}>
                <dt className={`gr-${i % 5}`}>{x.name}</dt>
                <dd><code>{x.body}</code>{x.comment && <small>megjegyzés: {x.comment}</small>}</dd>
              </div>
            ))}
          </dl>
        )}
        <div className="sg-row">
          <label htmlFor={`${id}-szoveg`}>A szöveg</label>
          <input id={`${id}-szoveg`} value={text} maxLength={80} onChange={(e) => setText(e.target.value)} spellCheck={false} autoComplete="off" autoCapitalize="none" />
        </div>
        {samples.length > 1 && <div className="gr-samples" role="group" aria-label="Kész próbák">{samples.map((s) => <button key={s} aria-pressed={s === text} onClick={() => setText(s)}>{seen(s) || "(üres)"}</button>)}</div>}
        {r && !r.error && (
          <div aria-live="polite">
            <div className="gr-text">
              {r.ok ? r.parts.map((p, i) => <span key={i} className={colour(p.name)}><b>{seen(p.text)}</b><small>{p.name}</small></span>)
                : <>{r.good && <span className="gr-good"><b>{seen(r.good)}</b><small>eddig jó</small></span>}<span className="gr-bad"><b>{r.bad ? seen(r.bad) : "∅"}</b><small>{r.bad ? "itt akadt el" : "itt elfogyott"}</small></span></>}
            </div>
            <div className={`verdict ${r.ok ? "ok" : "bad"}`}>{r.ok ? "✓ Az alakja megfelel." : `✗ Az alakja nem felel meg. Itt ez következhetne: ${r.wanted?.join(" vagy ")}.`}</div>
          </div>
        )}
        {r?.error && <p className="sg-unclear">{r.error}</p>}
      </div>
      <div className="viz-controls">
        <details><summary>A nyelvtan átírása</summary>
          <textarea className="stdin" aria-label="A nyelvtan szabályai" rows={5} maxLength={1000} value={rules} onChange={(e) => setRules(e.target.value)} spellCheck={false} />
          <small>Soronként egy szabály. Az utolsó az, amelyiknek a teljes szövegnek meg kell felelnie.</small>
        </details>
      </div>
    </>
  );
}
