// A flowchart out of indented text: a Python program, or a plan written in Hungarian ("ha …:", "minden …:").
// Both are read by the same rules, so the plan and the program made from it can be laid side by side (ADR 0032).
// No React here, so that Node can load the file (tests/test_flow.py).

export type FlowNode =
  | { kind: "step"; text: string; line: number; stops?: boolean }
  | { kind: "choice"; text: string; line: number; yes: FlowNode[]; no: FlowNode[] }
  | { kind: "loop" | "group"; text: string; line: number; body: FlowNode[] };

interface Line { indent: number; text: string; line: number }
type Head = "if" | "elif" | "else" | "loop" | "group";

/** Where the first colon stands that is not in a text or between brackets; -1 if there is none. */
function colonAt(text: string): number {
  let depth = 0;
  let quote = "";
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quote) { if (c === "\\") i++; else if (c === quote) quote = ""; continue; }
    if (c === '"' || c === "'") quote = c;
    else if ("([{".includes(c)) depth++;
    else if (")]}".includes(c)) depth--;
    else if (c === "#") return -1;
    else if (c === ":" && depth === 0) return i;
  }
  return -1;
}

function open(text: string): number {
  let depth = 0;
  let quote = "";
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quote) { if (c === "\\") i++; else if (c === quote) quote = ""; continue; }
    if (c === '"' || c === "'") quote = c;
    else if (c === "#") break;
    else if ("([{".includes(c)) depth++;
    else if (")]}".includes(c)) depth--;
  }
  return depth;
}

function linesOf(source: string, plan: boolean): Line[] {
  const out: Line[] = [];
  let depth = 0;
  source.split("\n").forEach((raw, i) => {
    const text = plan ? raw.trim().replace(/^([-*•]|\d+[.)])\s+/, "") : raw.trim();
    if (depth > 0) { // a statement that goes on
      out[out.length - 1].text += ` ${text}`;
      depth += plan ? 0 : open(text);
      return;
    }
    if (!text || (!plan && text.startsWith("#"))) return;
    out.push({ indent: raw.replaceAll("\t", "    ").search(/\S/), text, line: i + 1 });
    if (!plan) depth = open(text);
  });
  return out;
}

const PLAN_HEADS: [Head, RegExp][] = [
  ["elif", /^(?:különben|egyébként|máskülönben)[,\s]+ha(?=[\s:,])\s*/i],
  ["else", /^(?:különben|egyébként|máskülönben|ha nem)(?=[\s:,]|$)[\s,]*/i],
  ["if", /^ha(?=[\s:,])\s*/i],
  ["loop", /^(?=(?:amíg|minden|mindegyik|ismételd|addig|egyenként|sorra)(?=[\s:,]|$))/i],
];
const PYTHON_HEADS: [Head, RegExp][] = [
  ["if", /^if\b\s*/], ["elif", /^elif\b\s*/], ["else", /^else(?=\s*:)\s*/],
  ["loop", /^(?=(?:while|for)\b)/], ["group", /^(?=(?:def|class|with|try|except|finally|match|case)\b)/],
];

/** The head of a block: its kind, its condition, and what stands after the colon on the same line. */
function headOf(l: Line, plan: boolean, deeper: boolean): { head: Head; text: string; rest: string } | null {
  const at = colonAt(l.text);
  if (at === -1 && !(plan && deeper)) return null; // "ha kész, állj meg" in one breath is a step
  const cut = at === -1 ? l.text.length : at;
  for (const [head, re] of plan ? PLAN_HEADS : PYTHON_HEADS) {
    if (!re.test(l.text)) continue;
    return { head, text: l.text.slice(0, cut).replace(re, "").trim(), rest: at === -1 ? "" : l.text.slice(cut + 1).replace(plan ? /^$/ : /#.*$/, "").trim() };
  }
  return deeper && plan ? { head: "group", text: l.text.slice(0, cut).trim(), rest: "" } : null;
}

const STOPS = { python: /^(return|break|continue|raise|exit\()/, plan: /^(állj meg|vége|kilép|kész vagy)/i };

export function flowOf(source: string, lang: "python" | "plan"): FlowNode[] {
  const plan = lang === "plan";
  const lines = linesOf(source, plan);
  let at = 0;

  function body(h: { rest: string }, l: Line): FlowNode[] {
    const same: FlowNode[] = h.rest ? [step(h.rest, l.line)] : [];
    return at < lines.length && lines[at].indent > l.indent ? [...same, ...block(lines[at].indent)] : same;
  }
  const step = (text: string, line: number): FlowNode => (STOPS[lang].test(text) ? { kind: "step", text, line, stops: true } : { kind: "step", text, line });

  /** elif and else belong to the choice before them; the rest of the chain is what happens on "nem". */
  function otherwise(indent: number): FlowNode[] {
    const l = lines[at];
    if (!l || l.indent !== indent) return [];
    const h = headOf(l, plan, (lines[at + 1]?.indent ?? -1) > l.indent);
    if (h?.head === "elif") {
      at++;
      return [{ kind: "choice", text: h.text, line: l.line, yes: body(h, l), no: otherwise(indent) }];
    }
    if (h?.head === "else") { at++; return body(h, l); }
    return [];
  }

  function block(indent: number): FlowNode[] {
    const out: FlowNode[] = [];
    while (at < lines.length && lines[at].indent >= indent) {
      const l = lines[at++];
      const h = headOf(l, plan, (lines[at]?.indent ?? -1) > l.indent);
      if (!h) out.push(step(plan ? l.text : l.text.replace(/\s+#[^"']*$/, ""), l.line));
      else if (h.head === "if" || h.head === "elif") out.push({ kind: "choice", text: h.text, line: l.line, yes: body(h, l), no: otherwise(l.indent) });
      else out.push({ kind: h.head === "loop" ? "loop" : "group", text: h.head === "else" ? "különben" : h.text, line: l.line, body: body(h, l) });
    }
    return out;
  }
  return lines.length ? block(0) : [];
}

/** Is there anything to draw? A straight list of steps says the same without boxes. */
export const branches = (nodes: FlowNode[]): boolean => nodes.some((n) => n.kind === "choice" || n.kind === "loop" || (n.kind === "group" && branches(n.body)));

/** The plan as comments with the same indentation: the first draft of the program. */
export const asComments = (plan: string): string =>
  plan.split("\n").filter((l) => l.trim()).map((l) => l.replaceAll("\t", "    ").replace(/^(\s*)(?:(?:[-*•]|\d+[.)])\s+)?/, "$1# ").trimEnd()).join("\n");
