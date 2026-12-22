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
