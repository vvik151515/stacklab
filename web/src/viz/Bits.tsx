import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Row { value: number; bits: number[] }
interface Result extends Row {
  source: { kind: string; label: string };
  weights: number[];
  sum: string;
  signed: number;
  signed_sum: string;
  hex: string;
  mask?: Row;
  result?: Row;
}
type Op = "&" | "|" | "^";
interface Target { text: string; value: number }

const OPS: { op: Op; name: string; rule: string }[] = [
  { op: "&", name: "és", rule: "ott lesz 1, ahol mindkét sorban 1 áll" },
  { op: "|", name: "vagy", rule: "ott lesz 1, ahol legalább az egyik sorban 1 áll" },
  { op: "^", name: "kizáró vagy", rule: "ott lesz 1, ahol a két sor különbözik" },
];
const minus = (n: number) => String(n).replace("-", "−");

function Switches({ label, row, weights, flip, signed }: { label: string; row: Row; weights: number[]; flip?: (weight: number) => void; signed?: boolean }) {
  return (
    <div className="bits-row">
      <span className="bits-name">{label}</span>
      <div className={`bits-line w${weights.length}`} role="group" aria-label={label}>
        {row.bits.map((bit, k) => {
          const w = weights[k];
          const cls = `bit${bit ? " on" : ""}${signed && k === 0 ? " neg" : ""}`;
          return flip ? (
            <button key={w} className={cls} aria-pressed={bit === 1} aria-label={`a ${w} értékű bit`} onClick={() => flip(w)}>{bit}</button>
          ) : <span key={w} className={cls}>{bit}</span>;
        })}
      </div>
      <span className="bits-value">{row.value}</span>
    </div>
  );
}

/** A row of switches: the learner sets the bits, the page tells which numbers they can stand for. */
export function Bits({ data }: VizProps) {
  const width = Number(data.width ?? 8);
  const size = 2 ** width;
  const show = (data.show as string[]) ?? ["sum"];
  const targets = (data.targets as Target[]) ?? [];
  const [value, setValue] = useState(Number(data.value ?? 0));
  const [mask, setMask] = useState(data.mask === undefined ? null : Number(data.mask));
  const [op, setOp] = useState<Op>((data.op as Op) ?? "&");
  const [note, setNote] = useState("");
  const [met, setMet] = useState<number[]>([]);
  const { data: r } = useViz<Result>("bits", { value, width, mask, op }, 0);

  const put = (next: number, why = "") => {
    setValue(next);
    setNote(why);
    setMet((old) => (targets.some((t) => t.value === next) && !old.includes(next) ? [...old, next] : old));
  };
  const step = (by: 1 | -1) => {
    const next = (value + by + size) % size;
    const wrapped = Math.abs(next - value) > 1;
    const over = by === 1 ? `Körbefordult: ${size - 1} + 1 = ${size}, de ahhoz ${width + 1} bit kellene.` : `Körbefordult: 0 alá nincs hely, a legnagyobb szám jön.`;
    put(next, wrapped ? over : "");
  };
  if (!r) return <VizHead title={String(data.title ?? "Kapcsolgasd a biteket")} />;
  const signed = show.includes("signed");
  const chosen = OPS.find((o) => o.op === op)!;

  return (
    <>
      <VizHead title={String(data.title ?? "Kapcsolgasd a biteket")} source={r.source} />
      <div className="viz-canvas bits">
        <div className="bits-row weights">
          <span className="bits-name">ennyit ér</span>
          <div className={`bits-line w${width}`}>{r.weights.map((w, k) => <span key={w}>{signed && k === 0 ? `±${w}` : w}</span>)}</div>
          <span className="bits-value" />
        </div>
        <Switches label={mask === null ? "a bitek" : "érték"} row={r} weights={r.weights} signed={signed} flip={(w) => put(value ^ w)} />
        {r.mask && r.result && (
          <>
            <Switches label="maszk" row={r.mask} weights={r.weights} flip={(w) => setMask((m) => (m ?? 0) ^ w)} />
            <Switches label={`érték ${op} maszk`} row={r.result} weights={r.weights} />
          </>
        )}
        <div className="bits-readings" aria-live="polite">
          {show.includes("sum") && <p><b>Összeadva:</b> {r.sum}{r.sum.includes("+") && ` = ${r.value}`}</p>}
          {show.includes("hex") && <p><b>Tizenhatos alakban:</b> <code>{r.hex}</code></p>}
          {signed && <p><b>Előjelesen olvasva:</b> {r.signed_sum}{r.signed_sum.includes("+") && ` = ${minus(r.signed)}`}</p>}
          {r.mask && <p><code>{op}</code> ({chosen.name}): {chosen.rule}.</p>}
          {note && <p className="bits-note">{note}</p>}
        </div>
      </div>
      {(show.includes("count") || r.mask || targets.length > 0) && (
        <div className="bits-controls">
          {show.includes("count") && (
            <div className="bits-buttons">
              <button className="btn small" onClick={() => step(-1)}>− 1</button>
              <button className="btn small" onClick={() => step(1)}>+ 1</button>
            </div>
          )}
          {r.mask && (
            <div className="seg" role="group" aria-label="Művelet">
              {OPS.map((o) => <button key={o.op} aria-pressed={op === o.op} onClick={() => setOp(o.op)}><code>{o.op}</code> {o.name}</button>)}
            </div>
          )}
          {targets.length > 0 && (
            <div className="bits-targets">
              <span>Állítsd be:</span>
              {targets.map((t) => <span key={t.text} className={met.includes(t.value) ? "met" : ""}>{t.text}{met.includes(t.value) && " ✓"}</span>)}
            </div>
          )}
        </div>
      )}
    </>
  );
}
