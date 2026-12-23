import type { MemoryCell, MemoryObject, MemoryPicture } from "./types";

// Plain functions without React, so that tests/test_memory.py can run them.

export const pointsTo = (c: MemoryCell): number | null => ("to" in c ? c.to : null);

/** The names that stand for each object, in reading order. A name of a called function carries the function. */
export function namesOf(picture: MemoryPicture): string[][] {
  const out: string[][] = picture.objects.map(() => []);
  for (const f of picture.frames)
    for (const [name, c] of f.names) {
      const to = pointsTo(c);
      if (to !== null) out[to].push(f.name === "<modul>" || f.name.startsWith("<") ? name : `${name} (${f.name})`);
    }
  return out;
}

/** Objects with a name come first, then what they contain: a list of lists is read from left to right. */
export function columnsOf(picture: MemoryPicture): number[][] {
  const seen = new Set<number>();
  const out: number[][] = [];
  let next = picture.frames.flatMap((f) => f.names.map(([, c]) => pointsTo(c)));
  while (next.length > 0) {
    const column = [...new Set(next)].filter((k): k is number => k !== null && !seen.has(k)).sort((a, b) => a - b);
    if (column.length === 0) break;
    for (const k of column) seen.add(k);
    out.push(column);
    next = column.flatMap((k) => picture.objects[k].cells.map(([, c]) => pointsTo(c)));
  }
  return out;
}

const ROOM = 40; // characters that fit next to each other

/** Elements stand side by side as long as they fit, and under each other when arrows start from them. */
export const upright = (o: MemoryObject): boolean =>
  o.kind === "dict" || o.cells.some(([, c]) => "to" in c) || o.cells.reduce((n, [, c]) => n + ("text" in c ? c.text.length : 0) + 2, 0) > ROOM;

export interface Box { left: number; right: number; top: number; bottom: number }

/** An arrow from a cell to an object. It leaves its column straight, up to ``edge``, so it does not cross the boxes
 *  above and below. An object further back in the same column is reached around the right side. */
export function arrow(from: Box, to: Box, edge = from.right): string {
  const y1 = (from.top + from.bottom) / 2;
  const y2 = to.top + 12;
  const r = (n: number) => Math.round(n * 10) / 10;
  if (from.right < to.left) {
    const start = Math.min(Math.max(edge, from.right), to.left - 1);
    const bend = Math.max(18, (to.left - start) / 2);
    return `M${r(from.right)} ${r(y1)} H${r(start)} C${r(start + bend)} ${r(y1)} ${r(to.left - bend)} ${r(y2)} ${r(to.left)} ${r(y2)}`;
  }
  const out = Math.max(from.right, to.right) + 22;
  return `M${r(from.right)} ${r(y1)} C${r(out)} ${r(y1)} ${r(out)} ${r(y2)} ${r(to.right)} ${r(y2)}`;
}
