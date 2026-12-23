// One open text file: where the reading stands, and what has reached the disk (ADR 0035).
// No React here, so that Node can load it: tests/test_viz.py does the same steps with a real file and compares.

export type Move = "open r" | "open w" | "open a" | "read" | "readline" | "write" | "close";
export interface Line { code: string; answer: string; error?: boolean }
export interface FileState {
  disk: string; // what another program would find now
  mode: "" | "r" | "w" | "a";
  at: number; // the next character to read
  waiting: string; // written, but still in the memory of the program
  log: Line[];
  met: string[]; // what has happened at least once, for the goals
}

/** A text as Python shows it. */
export const repr = (t: string) => `'${t.replaceAll("\\", "\\\\").replaceAll("'", "\\'").replaceAll("\n", "\\n")}'`;

export const begin = (disk: string): FileState => ({ disk, mode: "", at: 0, waiting: "", log: [], met: [] });

export function step(s: FileState, move: Move, name: string, text = ""): FileState {
  const say = (code: string, answer: string, change: Partial<FileState> = {}, met = "") =>
    ({ ...s, ...change, log: [...s.log, { code, answer }], met: met && !s.met.includes(met) ? [...s.met, met] : s.met });
  const refuse = (code: string, answer: string): FileState => ({ ...s, log: [...s.log, { code, answer, error: true }] });

  if (move.startsWith("open")) {
    const mode = move.slice(5) as "r" | "w" | "a";
    const code = `f = open("${name}"${mode === "r" ? "" : `, "${mode}"`})`;
    if (s.mode) return refuse(code, "Ez a fájl már nyitva van. Az ábrában előbb zárd be.");
    return say(code, "", { mode, at: 0, waiting: "", disk: mode === "w" ? "" : s.disk }, mode === "w" && s.disk ? "emptied" : "");
  }
  const code = move === "write" ? `f.write(${repr(text).replace(/^'|'$/g, '"')})` : `f.${move}()`;
  if (!s.mode && !s.log.some((l) => l.code.startsWith("f = open"))) return refuse(code, "Még nincs megnyitott fájl.");
  if (!s.mode && move === "close") return say(code, ""); // closing it twice does no harm
  if (!s.mode) return refuse(code, "ValueError: I/O operation on closed file.");
  if (move === "close") return say(code, "", { mode: "", disk: s.disk + s.waiting, waiting: "" }, s.mode === "a" && s.waiting && s.disk ? "added" : "");
  if (move === "write") {
    if (s.mode === "r") return refuse(code, "io.UnsupportedOperation: not writable");
    return say(code, String(text.length), { waiting: s.waiting + text }, "waiting");
  }
  if (s.mode !== "r") return refuse(code, "io.UnsupportedOperation: not readable");
  const end = move === "read" ? s.disk.length : s.disk.indexOf("\n", s.at) + 1 || s.disk.length;
  return say(code, repr(s.disk.slice(s.at, end)), { at: end }, end === s.at && s.disk ? "nothing" : "");
}
