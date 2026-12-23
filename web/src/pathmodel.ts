/** Walking into nested data one step at a time, with the same errors as Python (tested against it). */
export type Json = null | boolean | number | string | Json[] | { [key: string]: Json };
export type Step = string | number;
export type Goal = "deep" | "none" | "missing" | "type";
export interface Place { step: string; kind: string; detail: string }
export interface Walk { places: Place[]; error: string; value: Json | undefined }
/** A piece of the JSON text: ``at`` is the value it belongs to, ``pick`` says that a click chooses that value. */
export interface Segment { text: string; at: Step[]; pick: boolean }

const INLINE = 46; // a list or an object this short stays on one line
const isList = (v: Json | undefined): v is Json[] => Array.isArray(v);
const isDict = (v: Json | undefined): v is { [key: string]: Json } => typeof v === "object" && v !== null && !isList(v);

const bracket = (s: Step) => (typeof s === "number" ? `[${s}]` : `["${s}"]`);
export const written = (steps: Step[], name: string) => name + steps.map(bracket).join("");

/** The steps of a typed path, or ``null`` if it is not a complete path yet. The name in front may be left out. */
export function read(text: string, name: string): Step[] | null {
  let rest = text.trim();
  if (rest.startsWith(name)) rest = rest.slice(name.length);
  const steps: Step[] = [];
  while (rest) {
    const m = /^\s*\[\s*(?:"([^"]*)"|'([^']*)'|(-?\d+))\s*\]\s*/.exec(rest);
    if (!m) return null;
    steps.push(m[3] !== undefined ? Number(m[3]) : m[1] ?? m[2]);
    rest = rest.slice(m[0].length);
  }
  return steps;
}

function type(v: Json | undefined): string {
  if (v === null) return "NoneType";
  if (typeof v === "boolean") return "bool";
  if (typeof v === "string") return "str";
  if (typeof v === "number") return Number.isInteger(v) ? "int" : "float";
  return isList(v) ? "list" : "dict";
}

const KIND: Record<string, string> = { NoneType: "None", bool: "igaz vagy hamis", str: "szöveg", int: "egész szám", float: "tört szám", list: "lista", dict: "szótár" };

export function python(v: Json): string {
  if (v === null) return "None";
  if (typeof v === "boolean") return v ? "True" : "False";
  return JSON.stringify(v);
}

function place(step: string, v: Json): Place {
  const kind = KIND[type(v)];
  if (isDict(v)) return { step, kind, detail: `${Object.keys(v).length} kulcs: ${Object.keys(v).join(", ")}` };
  if (isList(v)) return { step, kind, detail: v.length ? `${v.length} elem, az első sorszáma 0, az utolsóé ${v.length - 1}` : "üres" };
  return { step, kind, detail: python(v) };
}

function next(v: Json, s: Step): { value: Json } | { error: string } {
  if (isDict(v)) {
    if (typeof s === "string" && Object.hasOwn(v, s)) return { value: v[s] };
    return { error: `KeyError: ${typeof s === "string" ? `'${s}'` : s}` };
  }
  if (typeof v !== "string" && !isList(v)) return { error: `TypeError: '${type(v)}' object is not subscriptable` };
  if (typeof s === "string") return { error: isList(v) ? "TypeError: list indices must be integers or slices, not str" : "TypeError: string indices must be integers, not 'str'" };
  const found = v.at(s);
  if (found === undefined) return { error: `IndexError: ${isList(v) ? "list" : "string"} index out of range` };
  return { value: found };
}

/** Where each step leads; the walk ends where Python would stop. */
export function walk(data: Json, steps: Step[], name: string): Walk {
  const places = [place(name, data)];
  let value = data;
  for (const s of steps) {
    const to = next(value, s);
    if ("error" in to) return { places: [...places, { step: bracket(s), kind: "", detail: to.error }], error: to.error, value: undefined };
    value = to.value;
    places.push(place(bracket(s), value));
  }
  return { places, error: "", value };
}

export function met(w: Walk): Goal[] {
  const out: Goal[] = [];
  if (w.error.startsWith("KeyError")) out.push("missing");
  if (w.error.startsWith("TypeError")) out.push("type");
  if (w.value === null) out.push("none");
  if (w.value !== undefined && !isDict(w.value) && !isList(w.value) && w.places.length > 4) out.push("deep");
  return out;
}

/** The JSON text in pieces, laid out the way ``json.dumps(…, indent=2)`` does it, with short parts on one line. */
export function segments(data: Json, at: Step[] = [], indent = 0): Segment[] {
  if (!isDict(data) && !isList(data)) return [{ text: JSON.stringify(data), at, pick: true }];
  const entries: [Step, Json][] = isList(data) ? data.map((v, k) => [k, v]) : Object.entries(data);
  const [open, close] = isList(data) ? ["[", "]"] : ["{", "}"];
  const inline = at.length > 0 && JSON.stringify(data).length <= INLINE;
  const gap = inline ? "" : `\n${"  ".repeat(indent + 1)}`;
  const out: Segment[] = [{ text: open, at, pick: true }];
  entries.forEach(([key, value], k) => {
    const here = [...at, key];
    out.push({ text: k ? `,${gap || " "}` : gap, at, pick: false });
    if (typeof key === "string") out.push({ text: `"${key}"`, at: here, pick: true }, { text: ": ", at: here, pick: false });
    out.push(...segments(value, here, indent + 1));
  });
  out.push({ text: `${inline || !entries.length ? "" : `\n${"  ".repeat(indent)}`}${close}`, at, pick: false });
  return out;
}

export const inside = (at: Step[], chosen: Step[]) => chosen.length <= at.length && chosen.every((s, k) => s === at[k]);
