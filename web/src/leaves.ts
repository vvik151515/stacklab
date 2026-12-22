/** Focus mode shows one leaf of the chapter at a time: the beginning, each section, and the end. */

export const START = "eleje";
export const END = "vege";
export interface Leaf { id: string; title: string }

export function leavesOf(sections: { anchor: string; text: string }[]): Leaf[] {
  return [{ id: START, title: "A fejezet eleje" }, ...sections.map((s) => ({ id: s.anchor, title: s.text })), { id: END, title: "A fejezet vége" }];
}

/** The leaf to open for a place in the chapter; an unknown place opens the beginning. */
export function leafFor(leaves: Leaf[], anchor: string): Leaf {
  return leaves.find((l) => l.id === anchor) ?? leaves[0];
}

export function neighbours(leaves: Leaf[], id: string): { at: number; before: Leaf | null; after: Leaf | null } {
  const at = Math.max(0, leaves.findIndex((l) => l.id === id));
  return { at, before: leaves[at - 1] ?? null, after: leaves[at + 1] ?? null };
}
