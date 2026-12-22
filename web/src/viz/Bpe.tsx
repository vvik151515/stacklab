import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Result {
  source: { kind: string; label: string };
  merges: string[][];
  steps: { merge: string[] | null; count: number; words: { symbols: string[]; count: number }[] }[];
  encoded?: string[];
}

export function Bpe({ data }: VizProps) {
  const [corpus, setCorpus] = useState(String(data.corpus ?? "alma almafa almás körte körtefa"));
  const [word, setWord] = useState(String(data.word ?? "almafás"));
  const merges = Number(data.merges ?? 10);
  const [at, setAt] = useState(0);
  const { data: r, error } = useViz<Result>("tokenizer", { corpus, merges, word }, 150);
  const steps = r?.steps ?? [];
  const step = steps[Math.min(at, steps.length - 1)];
  const merged = step?.merge ? step.merge.join("") : null;
  const encodedNow = r ? encodeWith(word, r.merges.slice(0, Math.min(at, r.merges.length))) : [];

  return (
    <>
      <VizHead title={String(data.title ?? "Tokenizálás: így tanul a BPE")} source={r?.source} />
      <div className="viz-canvas">
        {error && <p className="error-box" style={{ padding: 0 }}>{error}</p>}
        {step && (
          <>
            <p className="merge-note">
              {step.merge ? (
                <>{at}. összevonás: a leggyakoribb pár <code>{step.merge[0]}</code> + <code>{step.merge[1]}</code> ({step.count}×) → új token: <code>{merged}</code></>
              ) : (
                <>Kiindulás: minden szó betűkre bomlik, a szó végét <code>·</code> jelzi.</>
              )}
            </p>
            <div className="bpe-words">
              {step.words.map((w, k) => (
                <span className="bpe-word" key={k}>
                  {w.symbols.map((s, j) => <span key={j} className={`sym ${merged && s.includes(merged) ? "new" : ""}`}>{s}</span>)}
                  <span className="count">×{w.count}</span>
                </span>
              ))}
            </div>
            <div style={{ marginTop: "1.1rem" }} className="small">
              <span className="muted">Egy új szó, „{word}” tokenjei ezen a ponton: </span>
              <span className="bpe-word">{encodedNow.map((s, j) => <span key={j} className="sym">{s}</span>)}</span>
              <span className="muted"> ({encodedNow.length} token)</span>
            </div>
          </>
        )}
      </div>
      <div className="scrub">
        <button className="btn quiet" onClick={() => setAt((a) => Math.max(0, a - 1))} disabled={at === 0}>Vissza</button>
        <input type="range" min={0} max={Math.max(0, steps.length - 1)} value={Math.min(at, steps.length - 1)} onChange={(e) => setAt(Number(e.target.value))} aria-label="Összevonási lépés" />
        <button className="btn" onClick={() => setAt((a) => Math.min(steps.length - 1, a + 1))} disabled={at >= steps.length - 1}>Következő összevonás</button>
        <span className="pos">{Math.min(at, steps.length - 1)} / {Math.max(0, steps.length - 1)}</span>
      </div>
      <div className="viz-controls">
        <label>Tanítószöveg (korpusz)<input type="text" value={corpus} onChange={(e) => { setCorpus(e.target.value); setAt(0); }} className="stdin" style={{ minHeight: 0 }} /></label>
        <label>Új szó<input type="text" value={word} onChange={(e) => setWord(e.target.value)} className="stdin" style={{ minHeight: 0 }} /></label>
      </div>
    </>
  );
}

/** Same rule as engine/stacklab/viz/tokenizer.encode: apply the learned merges in order. */
function encodeWith(word: string, merges: string[][]): string[] {
  let s = [...word.toLowerCase(), "·"];
  for (const [a, b] of merges) {
    const out: string[] = [];
    for (let i = 0; i < s.length; i++) {
      if (i + 1 < s.length && s[i] === a && s[i + 1] === b) (out.push(a + b), i++);
      else out.push(s[i]);
    }
    s = out;
  }
  return s;
}
