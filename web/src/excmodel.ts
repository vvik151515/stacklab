// One exception on its way up through three levels of calls, and the except lines that may stop it.
// No React here, so that Node can load it: tests/test_viz.py runs every program made here with the real Python.

export type Fault = "none" | "file" | "value" | "typo";
export type Handler = "" | "ValueError" | "OSError" | "Exception";
export interface Setting { inner: Handler; loop: Handler; main: Handler } // around the conversion, the row, the whole
export type State = "ran" | "raised" | "passed" | "caught" | "skipped";
export interface Line { text: string; state: State }
export interface Stop { place: string; what: "raised" | "passed" | "caught" }
export interface Outcome { lines: Line[]; output: string[]; error: string; climb: Stop[] }

const NAME = "adatok.txt";
export const rows = (fault: Fault): string[] => (fault === "value" ? ["10", "tíz", "5"] : ["10", "5"]);

const FAMILY: Record<string, string[]> = {
  ValueError: ["ValueError", "Exception"],
  FileNotFoundError: ["OSError", "Exception"],
  NameError: ["Exception"],
};
export const catches = (handler: Handler, raised: string) => FAMILY[raised].includes(handler);

/** A part of the program that may stand in a try block. */
function guarded(indent: string, body: string, handler: Handler, answer: string): string[] {
  if (!handler) return [indent + body];
  return [`${indent}try:`, `${indent}    ${body}`, `${indent}except ${handler}:`, `${indent}    ${answer}`];
}

export function program(fault: Fault, s: Setting): string[] {
  return [
    "def szam(sor):",
    ...guarded("    ", `return int(${fault === "typo" ? "sro" : "sor"})`, s.inner, "return 0"),
    "",
    "def osszeg(nev):",
    "    eredmeny = 0",
    '    with open(nev, encoding="utf-8") as f:',
    "        for sor in f:",
    ...guarded("            ", "eredmeny += szam(sor)", s.loop, 'print("Kimarad:", sor.strip())'),
    "    return eredmeny",
    "",
    ...guarded("", `print("Összeg:", osszeg("${NAME}"))`, s.main, 'print("Nem sikerült.")'),
    'print("Vége")',
  ];
}

export function run(fault: Fault, s: Setting): Outcome {
  const text = program(fault, s);
  const at = (start: string, from = 0) => text.findIndex((t, i) => i >= from && t.trim().startsWith(start));
  const state: State[] = text.map(() => "skipped");
  const rank: State[] = ["skipped", "ran", "passed", "raised", "caught"];
  const mark = (i: number, what: State) => { if (rank.indexOf(what) > rank.indexOf(state[i])) state[i] = what; };
  const output: string[] = [];
  let climb: Stop[] = [];
  let first = true; // the way of the first exception is the one to show
  const went = (place: string, what: Stop["what"]) => { if (first) climb = [...climb, { place, what }]; };

  /** Does the try block around line ``i`` stop the exception? The except line runs either way, to be compared. */
  const stopped = (i: number, handler: Handler, raised: string, place: string): boolean => {
    if (!handler) return false;
    const hit = catches(handler, raised);
    mark(i + 1, hit ? "caught" : "ran");
    if (hit) { mark(i + 2, "ran"); went(place, "caught"); first = false; }
    return hit;
  };
  const tried = (i: number, handler: Handler) => { mark(i, "ran"); if (handler) mark(i - 1, "ran"); };

  const convert = at("return int(");
  const open = at("with open(");
  const row = at("eredmeny += ");
  const call = at('print("Összeg:"');

  /** The value of one row, or the name of the exception that leaves ``szam``. */
  const szam = (sor: string): number | string => {
    tried(convert, s.inner);
    const raised = fault === "typo" ? "NameError" : /^\d+$/.test(sor) ? "" : "ValueError";
    if (!raised) return Number(sor);
    mark(convert, "raised");
    went("szam", "raised");
    return stopped(convert, s.inner, raised, "szam") ? 0 : raised;
  };
  const osszeg = (): number | string => {
    mark(at("eredmeny = 0"), "ran");
    mark(open, "ran");
    if (fault === "file") { mark(open, "raised"); went("osszeg", "raised"); return "FileNotFoundError"; }
    let sum = 0;
    mark(at("for sor in f"), "ran");
    for (const sor of rows(fault)) {
      tried(row, s.loop);
      const value = szam(sor);
      if (typeof value === "number") { sum += value; continue; }
      mark(row, "passed");
      if (!stopped(row, s.loop, value, "a ciklus")) { went("osszeg", "passed"); return value; }
      output.push(`Kimarad: ${sor}`);
    }
    mark(at("return eredmeny"), "ran");
    return sum;
  };

  mark(at("def szam"), "ran");
  mark(at("def osszeg"), "ran");
  tried(call, s.main);
  const value = osszeg();
  let error = "";
  if (typeof value === "number") output.push(`Összeg: ${value}`);
  else {
    mark(call, "passed");
    if (stopped(call, s.main, value, "a főprogram")) output.push("Nem sikerült.");
    else { went("a főprogram", "passed"); error = value; }
  }
  if (!error) { output.push("Vége"); mark(text.length - 1, "ran"); }
  return { lines: text.map((t, i) => ({ text: t, state: state[i] })), output, error, climb };
}

export type Goal = "row" | "file" | "hidden" | "honest";
/** Has the learner reached the goal with this fault and these except lines? */
export function reached(goal: Goal, fault: Fault, s: Setting): boolean {
  const now = run(fault, s);
  if (goal === "row") return fault === "value" && now.output.includes("Kimarad: tíz") && now.output.includes("Összeg: 15");
  if (goal === "file") return fault === "file" && !now.error;
  if (goal === "hidden") return fault === "typo" && !now.error;
  return !run("file", s).error && !run("value", s).error && run("typo", s).error === "NameError";
}
