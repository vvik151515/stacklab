import { useState } from "react";
import { article } from "../labels";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Char { i: number; ch: string; role: "outside" | "string" | "open" | "close" | "escape" | "escaped"; typographic: string | null }
interface Result {
  source: { kind: string; label: string };
  chars: Char[];
  unclosed: boolean;
  verdict: { ok: true; value: unknown } | { ok: false; message: string; pos: number; line: number; column: number };
}

const ROLE: Record<string, string> = {
  outside: "a szövegen kívül",
  string: "egy szöveg (string) belsejében",
  open: "itt kezdődik egy string",
  close: "itt ér véget a string",
  escape: "visszaper: a következő karakter nem zár le",
  escaped: "levédett karakter",
};

export function JsonScan({ data }: VizProps) {
  const samples = (data.samples as { label: string; text: string }[]) ?? [{ label: "példa", text: String(data.text ?? '{"a": "b"}') }];
  const [pick, setPick] = useState(0);
  const [text, setText] = useState(samples[0].text);
  const [cursor, setCursor] = useState<number | null>(null);
  const { data: r } = useViz<Result>("jsonscan", { text });
  const errPos = r && !r.verdict.ok ? r.verdict.pos : -1;
  const cur = cursor !== null && r ? r.chars[cursor] : null;
  const onKey = (e: React.KeyboardEvent) => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!step || !r) return;
    e.preventDefault();
    setCursor((c) => (c === null ? 0 : Math.min(r.chars.length - 1, Math.max(0, c + step))));
  };

  return (
    <>
      <VizHead title={String(data.title ?? "Így olvassa a JSON-értelmező a szöveget")} source={r?.source} />
      <div className="viz-canvas">
        {samples.length > 1 && (
          <div className="seg" role="group" aria-label="Minta" style={{ marginBottom: "0.9rem" }}>
            {samples.map((s, k) => (
              <button key={k} aria-pressed={pick === k} onClick={() => { setPick(k); setText(s.text); setCursor(null); }}>{s.label}</button>
            ))}
          </div>
        )}
        {r && (
          <div className="scan" role="slider" tabIndex={0} aria-label="Karakter" aria-valuemin={0} aria-valuemax={r.chars.length - 1} aria-valuenow={cursor ?? 0} aria-valuetext={cur ? `${cur.ch}: ${ROLE[cur.role]}` : undefined} onKeyDown={onKey} onMouseLeave={() => setCursor(null)}>
            {r.chars.map((c) => (
              // biome-ignore lint/a11y/noStaticElementInteractions: the arrow keys reach every character as well
              <span
                key={c.i}
                className={[c.role !== "outside" ? "in-str" : "", c.i === errPos ? "bad" : "", c.i === cursor ? "cursor" : "", c.typographic ? "typo" : ""].join(" ")}
                style={c.role === "open" || c.role === "close" ? { color: "var(--petrol)", fontWeight: 700 } : c.typographic ? { textDecoration: "underline wavy var(--ochre)" } : undefined}
                onMouseEnter={() => setCursor(c.i)}
              >
                {c.ch === " " ? "\u00a0" : c.ch}
              </span>
            ))}
          </div>
        )}
        <p className="small" style={{ minHeight: "2.6em", margin: "0.7rem 0 0" }}>
          {cur ? (
            <><code>{cur.ch === " " ? "␠" : cur.ch}</code> {article(cur.i)} {cur.i}. helyen: {ROLE[cur.role]}{cur.typographic && <>; ez a {cur.typographic}, a JSON számára közönséges betű</>}.</>
          ) : (
            <span className="muted">Vidd az egeret egy karakterre, vagy lépkedj a nyilakkal: megmutatja, hol tart az értelmező. Zöld: string belseje; kék: a stringet nyitó és záró " jel.</span>
          )}
        </p>
        {r && (
          <div className={`verdict ${r.verdict.ok ? "ok" : "bad"}`} style={{ marginTop: "0.4rem" }}>
            {r.verdict.ok ? "✓ json.loads: érvényes JSON" : `✗ json.loads: ${r.verdict.message} (${article(r.verdict.pos)} ${r.verdict.pos}. karakternél)`}
          </div>
        )}
      </div>
      <div className="viz-controls">
        <label>Próbáld ki a saját szövegeddel<input className="stdin" style={{ minHeight: 0, fontSize: "0.9rem" }} value={text} onChange={(e) => setText(e.target.value)} spellCheck={false} /></label>
      </div>
    </>
  );
}
