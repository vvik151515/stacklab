import type { AstNode, CalcRow, TraceView } from "./types";

// Plain functions without React, so that tests/test_web_labels.py can run them on the real chapters.

export const KIND: Record<string, string> = { list: "lista", dict: "szótár", set: "halmaz", tuple: "tuple", frozenset: "frozenset" };
export const FRAME: Record<string, string> = { "<modul>": "főprogram", "<lambda>": "lambda", "<genexpr>": "generátorkifejezés" };

export function textOf(n: AstNode): string {
  if (n.type === "text" || n.type === "inline_code" || n.type === "term") return n.text ?? "";
  if (n.type === "softbreak") return " ";
  return (n.children ?? []).map(textOf).join("");
}

/** "3. kérdés" -> "3. kérdés: melyik eszköz kell?" for a question about choosing. */
export function questionTitle(name: string, choose: boolean): string {
  return choose ? `${name}: melyik eszköz kell?` : name;
}

/** The question behind each viewpoint of a comparison; the same names as in core/compare.py. */
export const VIEWPOINTS: Record<string, string> = {
  "átlátható": "Melyiket érti meg hamarabb, aki most látja először?",
  "karbantartható": "Ha egy szabály változik, melyikben kell kevesebb helyen átírni?",
  "bővíthető": "Ha új eset jön, melyikhez kell kevesebb új kód?",
  "hatékony": "Melyik végez kevesebb fölösleges munkát?",
  "megbízható": "Melyik ad ritkábban csendben rossz eredményt?",
};

/** One row of a comparison: ``**Átlátható** B: the reason``. */
export function viewpoint(li: AstNode): { name: string; side: string; why: AstNode[] } {
  const flat = (nodes: AstNode[]): AstNode[] => nodes.flatMap((c) => (c.type === "inline" || c.type === "paragraph" ? flat(c.children ?? []) : [c]));
  const inline = flat(li.children ?? []);
  const at = inline.findIndex((c) => c.type === "strong");
  const [first, ...rest] = inline.slice(at + 1);
  const m = /^\s*(A|B|egyforma):\s*/.exec(first?.text ?? "");
  return { name: textOf(inline[at]).toLowerCase(), side: m?.[1] ?? "", why: [{ ...first, text: (first?.text ?? "").slice(m?.[0].length ?? 0) }, ...rest] };
}

export const capital = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

/** An entry of the Ctrl+K list. Of a question only the question: its list marks the right answer. */
export function jumpLabel(n: AstNode, name: string): string {
  const shown = n.attrs?.name === "check" ? { ...n, children: n.children?.filter((c) => c.type === "paragraph") } : n;
  return `${name}: ${textOf(shown).slice(0, 60)}`;
}

/** The Hungarian definite article before a number: "az 5.", "az 1.", but "a 10.". */
export function article(n: number | null | undefined): string {
  if (n == null) return "a";
  const s = String(n);
  return n === 1 || s[0] === "5" || (n >= 1000 && n < 2000) ? "az" : "a";
}

/** "2. példa" -> "a 2. példához" */
export function toExample(name: string | undefined): string {
  return name ? `${article(Number.parseInt(name, 10))} ${name.replace(/példa$/, "példához")}` : "a példához";
}

/** "5. fejezet"; a chapter of a private pack has no number and is called an insert. */
export function chapterLabel(n: number | null | undefined): string {
  return n ? `${n}. fejezet` : "betét";
}

/** The same with its article: "az 5. fejezet", "egy betét". */
export function theChapter(n: number | null | undefined, capital = false): string {
  const s = n ? `${article(n)} ${n}. fejezet` : "egy betét";
  return capital ? s[0].toUpperCase() + s.slice(1) : s;
}

/** A title with its number in front, when it has one. */
export function numbered(n: number | null | undefined, title: string): string {
  return n ? `${n}. ${title}` : title;
}

/** What the comparison of a prediction says about the first line that differs. */
export function firstDifference(line: number, spaces: boolean): string {
  return spaces ? `Majdnem: ${article(line)} ${line}. sorban csak a szóközök térnek el` : `✗ Az első eltérés ${article(line)} ${line}. sorban van`;
}

const linesOf = (a: number, b: number) => (a === b ? `${article(a)} ${a}. sor` : `${article(a)} ${a}–${b}. sor`);

const CONDITION = /^\s*(if|elif|while)\b/;

/** What happened at one step of a recorded run, in a sentence. Empty when the calculation says it all. */
export function stepNote(v: Pick<TraceView, "kind" | "phase" | "test" | "skip" | "loop" | "calls" | "exception" | "value" | "function">, code = ""): string {
  const passed = v.skip ? code.split("\n").slice(v.skip[0] - 1, v.skip[1]) : [];
  const unasked = passed.some((l) => /^\s*elif\b/.test(l)) ? " A többi feltételt már meg sem nézi." : "";
  const left = v.skip ? ` Kimarad ${linesOf(v.skip[0], v.skip[1])}.` : "";
  if (v.exception) return `Itt elakadt a program: ${v.exception}`;
  if (v.phase === "into") return v.calls?.startsWith("<") ? "Ez a sor itt még nincs kész: előbb a benne lévő rész fut le." : `Ez a sor függvényt hív: a program most belép ebbe: ${v.calls}. Ha végzett, ide tér vissza.`;
  if (v.kind === "if") return v.test ? `A feltétel igaz: a beljebb kezdődő sorok következnek.${left}${unasked}` : `A feltétel hamis.${left}`;
  if (v.kind === "while") return v.test ? "A feltétel igaz: jön még egy kör." : `A feltétel hamis: a ciklus véget ért.${left}`;
  if (v.kind === "for") return v.loop === "next" ? "A ciklus a következő elemre lép." : "Elfogytak az elemek: a ciklus véget ért.";
  if (v.kind === "functiondef") return "Elkészült a függvény, de a törzse még nem futott le. Akkor fog, amikor valami meghívja.";
  if (v.value) return v.value.repr === "None" && v.kind !== "return" ? "A függvény a végére ért. Nem adott vissza értéket (None)." : `A függvény ezt adja vissza: ${v.value.repr}`;
  if (v.phase === "back") return "A függvény végzett, és a program befejezte ezt a sort.";
  return "";
}

/** Why a part of a line was never calculated. */
export function skipReason(why: CalcRow["why"]): string {
  if (why === "and") return "az and bal oldala hamis, ezért ez már nem változtat az eredményen";
  if (why === "or") return "az or bal oldala igaz, ezért ez már nem változtat az eredményen";
  return "a feltétel a másik értéket választotta";
}

/** What a run did with a line. A condition that was false and one that was never looked at are not the same. */
export interface Mark { state: "ran" | "skip"; test?: boolean; by?: number; byTest?: boolean }

/** Which lines ran and which were passed over, up to a step. The latest event decides: a loop may skip and then run. */
export function lineMarks(views: Pick<TraceView, "line" | "skip" | "test">[], upTo: number): Map<number, Mark> {
  const out = new Map<number, Mark>();
  for (const v of views.slice(0, upTo + 1)) {
    if (v.skip) for (let n = v.skip[0]; n <= v.skip[1]; n++) out.set(n, { state: "skip", by: v.line, byTest: v.test });
    out.set(v.line, { state: "ran", test: v.test });
  }
  return out;
}

/** The word shown at the end of a condition. */
export function verdictOf(m: Mark | undefined, text: string): "igaz" | "hamis" | "nem vizsgálta" | "" {
  if (!m || !CONDITION.test(text)) return "";
  if (m.state === "skip") return "nem vizsgálta";
  return m.test === undefined ? "" : m.test ? "igaz" : "hamis";
}

/** Why a line was passed over. */
export function skipNote(m: Mark | undefined, text: string): string | undefined {
  if (m?.state !== "skip") return undefined;
  const from = `${article(m.by ?? 0)} ${m.by}. sor`;
  if (!m.byTest) return CONDITION.test(text) ? `A program ezt a feltételt nem vizsgálta meg: ${from} feltétele hamis, ezért az alatta lévő rész kimaradt.` : `Kimaradt, mert ${from} feltétele hamis.`;
  if (/^\s*elif\b/.test(text)) return `A program ezt a feltételt nem vizsgálta meg: ${from} feltétele már igaz volt, és egy elágazásból csak egy ág fut le.`;
  return `Kimaradt, mert ${from} feltétele igaz, és egy elágazásból csak egy ág fut le.`;
}

/** The decisions of a run with their values: an explanation that follows the program, whatever values it got. */
export function decisions(views: TraceView[], code: string, most = 6): { line: number; text: string; test: boolean; note: string }[] {
  return views.filter((v) => v.test !== undefined).slice(0, most).map((v) => {
    const whole = v.rows.filter((r) => r.skipped === undefined).at(-1)?.expr ?? "";
    return { line: v.line, text: whole, test: Boolean(v.test), note: stepNote(v, code) };
  });
}
