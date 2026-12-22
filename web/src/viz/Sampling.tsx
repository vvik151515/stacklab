import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Result {
  source: { kind: string; label: string };
  tokens: string[];
  probs: number[];
  kept: boolean[];
  final: number[];
  greedy: number;
  draws: number[];
}

const pct = (x: number) => (x >= 0.995 ? "100%" : x < 0.0005 ? "0%" : `${(x * 100).toFixed(x < 0.1 ? 1 : 0)}%`);
const show = (t: string) => (t === " " ? "␠" : t.replace(/\n/g, "⏎"));

export function Sampling({ data }: VizProps) {
  const tokens = (data.tokens as string[]) ?? [];
  const logits = (data.logits as number[]) ?? [];
  const [temperature, setT] = useState(Number(data.temperature ?? 1));
  const [topK, setK] = useState(Number(data.top_k ?? 0));
  const [topP, setP] = useState(Number(data.top_p ?? 1));
  const [seed, setSeed] = useState(Number(data.seed ?? 1));
  const draws = Number(data.draws ?? 24);
  const { data: r, error } = useViz<Result>("sampling", { tokens, logits, temperature, top_k: topK, top_p: topP, seed, draws });
  const max = r ? Math.max(...r.probs, ...r.final, 0.0001) : 1;

  return (
    <>
      <VizHead title={String(data.title ?? "Mintavételezés: hőmérséklet, top-k, top-p")} source={r?.source} />
      <div className="viz-canvas">
        {data.context ? (
          <p className="small" style={{ margin: "0 0 0.9rem" }}>
            <span className="muted">Az eddigi szöveg: </span>
            <code style={{ whiteSpace: "pre-wrap" }}>{String(data.context)}</code>
            <span className="muted"> … a következő token?</span>
          </p>
        ) : null}
        {error && <p className="error-box" style={{ padding: 0 }}>{error}</p>}
        {r && (
          <div className="bars" role="table" aria-label="Valószínűségek tokenenként">
            {r.tokens.map((t, i) => (
              <div key={i} className={`bar-row ${r.kept[i] ? "" : "cut"} ${r.greedy === i ? "greedy" : ""}`} role="row">
                <span className="tok" role="cell">{show(t)}</span>
                <span className="bar-track" role="cell" aria-label={`eredeti ${pct(r.probs[i])}, szűrés után ${pct(r.final[i])}`}>
                  <span className="bar-raw" style={{ width: `${(r.probs[i] / max) * 100}%` }} />
                  <span className="bar-final" style={{ width: `${(r.final[i] / max) * 100}%` }} />
                </span>
                <span className="pct" role="cell">{pct(r.final[i])}</span>
              </div>
            ))}
          </div>
        )}
        <div className="legend">
          <span><i style={{ background: "var(--rule-strong)" }} />hőmérséklet után</span>
          <span><i style={{ background: "var(--petrol)" }} />szűrés után, ebből húz</span>
          <span>● a legvalószínűbb (mohó választás)</span>
        </div>
        {r && (
          <>
            <div className="small muted" style={{ marginTop: "0.9rem" }}>{draws} húzás ugyanebből az eloszlásból (mag: {seed})</div>
            <div className="draws">{r.draws.map((d, k) => <span key={k}>{show(r.tokens[d])}</span>)}</div>
          </>
        )}
      </div>
      <div className="viz-controls">
        <label>
          <span>Hőmérséklet <span className="val">{temperature.toFixed(2)}</span>{temperature === 0 && <span className="muted"> (mohó)</span>}</span>
          <input type="range" min={0} max={2} step={0.05} value={temperature} onChange={(e) => setT(Number(e.target.value))} />
        </label>
        <label>
          <span>Top-k <span className="val">{topK || "ki"}</span></span>
          <input type="range" min={0} max={tokens.length} step={1} value={topK} onChange={(e) => setK(Number(e.target.value))} />
        </label>
        <label>
          <span>Top-p <span className="val">{topP.toFixed(2)}</span></span>
          <input type="range" min={0.05} max={1} step={0.05} value={topP} onChange={(e) => setP(Number(e.target.value))} />
        </label>
        <label>
          <span>Véletlen mag <span className="val">{seed}</span></span>
          <span className="btn-row">
            <button className="btn" onClick={() => setSeed((s) => s + 1)}>Új húzássorozat</button>
            <button className="btn quiet" onClick={() => { setT(Number(data.temperature ?? 1)); setK(0); setP(1); setSeed(1); }}>Alaphelyzet</button>
          </span>
        </label>
      </div>
    </>
  );
}
