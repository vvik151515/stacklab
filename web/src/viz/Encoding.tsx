import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Byte { hex: string; bits: string; lead: number }
interface Char { ch: string; code: string; name: string; hidden: boolean; lost: boolean; bytes: Byte[] }
interface Result {
  source: { kind: string; label: string };
  chars: Char[];
  length: number;
  size: number;
  read?: { text: string; error: string | null; same: boolean };
}

const CODECS: [string, string][] = [
  ["utf-8", "UTF-8"],
  ["cp1250", "cp1250 (közép-európai Windows)"],
  ["cp1252", "cp1252 (nyugati Windows)"],
  ["cp852", "cp852 (régi magyar DOS)"],
  ["latin-1", "latin-1 (nyugat-európai)"],
];

function Pick({ label, value, set }: { label: string; value: string; set: (v: string) => void }) {
  return (
    <label>{label}
      <select value={value} onChange={(e) => set(e.target.value)}>{CODECS.map(([id, name]) => <option key={id} value={id}>{name}</option>)}</select>
    </label>
  );
}

/** The learner's own text taken apart: characters, code points, bytes, and the same bytes read with another table. */
export function Encoding({ data }: VizProps) {
  const samples = (data.samples as { label: string; text: string }[]) ?? [{ label: "Győr", text: "Győr" }];
  const [text, setText] = useState(samples[0].text);
  const [write, setWrite] = useState(String(data.write ?? "utf-8"));
  const [read, setRead] = useState(data.read ? String(data.read) : null);
  const { data: r } = useViz<Result>("encoding", { text, write, read });
  const title = String(data.title ?? "Szövegből bájt");
  if (!r) return <VizHead title={title} />;

  return (
    <>
      <VizHead title={title} source={r.source} />
      <div className="viz-canvas">
        <div className="enc-chars">
          {r.chars.map((c, i) => (
            <div key={i} className={`enc-char${c.hidden ? " hidden" : ""}`}>
              <span className="enc-ch">{c.hidden ? "nem látszik" : c.ch === " " ? "szóköz" : c.ch}</span>
              <span className="enc-code">{c.code}</span>
              {Boolean(data.names) && <span className="enc-name">{c.name.toLowerCase()}</span>}
              <span className="enc-bytes">
                {c.bytes.map((b, k) => (
                  <span key={k} className={`enc-byte${c.lost ? " lost" : ""}`}>
                    {b.hex}
                    {Boolean(data.bits) && <small><b>{b.bits.slice(0, b.lead)}</b>{b.bits.slice(b.lead)}</small>}
                  </span>
                ))}
              </span>
            </div>
          ))}
        </div>
        <p className="enc-sum">{r.length} karakter, {r.size} bájt{r.chars.some((c) => c.lost) && "; ami ebben a táblázatban nincs benne, abból kérdőjel lett"}</p>
        {r.read && (
          <div className={`verdict ${r.read.same ? "ok" : "bad"}`}>
            <span className="enc-read">{r.read.text}</span>
            {r.read.error ? ` ${r.read.error}` : r.read.same ? " ugyanaz a szöveg jött vissza" : " más szöveg lett belőle, hibaüzenet nélkül"}
          </div>
        )}
      </div>
      <div className="viz-controls">
        <label>Írj be bármit<input className="stdin" style={{ minHeight: 0, fontSize: "0.9rem" }} maxLength={40} value={text} onChange={(e) => setText(e.target.value)} spellCheck={false} /></label>
        {samples.length > 1 && (
          <div>
            <div>vagy válassz</div>
            <div className="seg" role="group" aria-label="Minta">{samples.map((s) => <button key={s.label} aria-pressed={text === s.text} onClick={() => setText(s.text)}>{s.label}</button>)}</div>
          </div>
        )}
        {read !== null && <><Pick label="Ezzel írták" value={write} set={setWrite} /><Pick label="Ezzel olvassák" value={read} set={setRead} /></>}
      </div>
    </>
  );
}
