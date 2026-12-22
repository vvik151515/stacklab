/** Compares what the learner expected with what the program printed. No imports, so Node can test it directly. */

export const norm = (s: string) => s.replace(/\r\n/g, "\n").trim();
export const head = (s: string, lines?: string) => (lines ? s.replace(/\r\n/g, "\n").split("\n").slice(0, Number(lines)).join("\n") : s);

export interface Outcome {
  right: boolean;
  /** the first line that differs, from 1; 0 if none does */
  line: number;
  guessed: string | null; // null: the prediction has no such line
  printed: string | null; // null: the program printed no such line
  /** only the number of spaces differs in that line */
  spaces: boolean;
}

/** Spaces at the end of a line and empty lines at the end cannot be seen, so they do not count. */
const lines = (s: string) => {
  const out = s.replace(/\r\n/g, "\n").split("\n").map((l) => l.trimEnd());
  while (out.length && out[out.length - 1] === "") out.pop();
  return out;
};

export function compare(guess: string, output: string): Outcome {
  const g = lines(guess);
  const o = lines(output);
  for (let k = 0; k < Math.max(g.length, o.length); k++) {
    if (g[k] === o[k]) continue;
    const both = g[k] !== undefined && o[k] !== undefined;
    return {
      right: false,
      line: k + 1,
      guessed: g[k] ?? null,
      printed: o[k] ?? null,
      spaces: both && g[k].replace(/\s+/g, "") === o[k].replace(/\s+/g, ""),
    };
  }
  return { right: true, line: 0, guessed: null, printed: null, spaces: false };
}

/** The name of the error that stopped the program: "NameError", or "" if there was none. */
export function errorName(stderr: string): string {
  const named = stderr.replace(/\r\n/g, "\n").split("\n").filter((l) => /^[A-Za-z_][\w.]*(:|$)/.test(l) && !l.startsWith("Traceback"));
  return named.length ? named[named.length - 1].split(":")[0].split(".").pop()! : "";
}

export const sameError = (guess: string, name: string) => name !== "" && guess.trim().replace(/:.*$/s, "").toLowerCase() === name.toLowerCase();
