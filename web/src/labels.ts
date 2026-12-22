import type { AstNode } from "./types";

// Plain functions without React, so that tests/test_web_labels.py can run them on the real chapters.

export function textOf(n: AstNode): string {
  if (n.type === "text" || n.type === "inline_code" || n.type === "term") return n.text ?? "";
  if (n.type === "softbreak") return " ";
  return (n.children ?? []).map(textOf).join("");
}

const id = (n: AstNode) => (n.attrs?.params as Record<string, string> | undefined)?.id ?? "";

/** An entry of the Ctrl+K list. Of a question only the question: its list marks the right answer. */
export function jumpLabel(n: AstNode): string {
  const shown = n.attrs?.name === "check" ? { ...n, children: n.children?.filter((c) => c.type === "paragraph") } : n;
  return `${id(n)}: ${textOf(shown).slice(0, 60)}`;
}

/** The Hungarian definite article before a number: "az 5.", "az 1.", but "a 10.". */
export function article(n: number | null | undefined): string {
  if (n == null) return "a";
  const s = String(n);
  return n === 1 || s[0] === "5" || (n >= 1000 && n < 2000) ? "az" : "a";
}

/** What the comparison of a prediction says about the first line that differs. */
export function firstDifference(line: number, spaces: boolean): string {
  return spaces ? `Majdnem: ${article(line)} ${line}. sorban csak a szóközök térnek el` : `✗ Az első eltérés ${article(line)} ${line}. sorban van`;
}
