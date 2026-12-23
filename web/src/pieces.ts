// Plain functions without React, so that tests/test_web_labels.py can run them.

export interface Placed { k: number; depth: number }

const INDENT = 4;
const lastLine = (text: string) => text.split("\n").filter((l) => l.trim()).pop() ?? "";

/** How deep the next line usually starts: one deeper after a colon, otherwise where the last line stood. */
export function nextDepth(above: string, depth: number): number {
  const line = lastLine(above);
  const own = Math.floor((/^ */.exec(line)![0].length) / INDENT);
  return depth + own + (line.trimEnd().endsWith(":") ? 1 : 0);
}

export const deepen = (text: string, depth: number): string =>
  text.split("\n").map((l) => (l.trim() ? " ".repeat(INDENT * depth) + l : l)).join("\n");

/** Moves the piece at `at` one place up (-1) or down (+1). */
export function moved(placed: Placed[], at: number, by: number): Placed[] {
  const to = at + by;
  if (to < 0 || to >= placed.length) return placed;
  const out = [...placed];
  [out[at], out[to]] = [out[to], out[at]];
  return out;
}
