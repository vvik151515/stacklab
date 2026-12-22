import { useEffect } from "react";
import { neighbours, type Leaf } from "../leaves";

/** The bar of the focus mode: where the learner is, one step back or forward, and the way out. */
export function FocusBar({ leaves, leaf, open, leave }: { leaves: Leaf[]; leaf: string; open: (id: string) => void; leave: () => void }) {
  const { at, before, after } = neighbours(leaves, leaf);
  useEffect(() => {
    const on = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement;
      // Esc also closes the search and leaves the editor; those come first
      if (e.key !== "Escape" || e.defaultPrevented || t.isContentEditable || t.closest?.("input, textarea, select, [role=dialog]")) return;
      leave();
    };
    window.addEventListener("keydown", on);
    return () => window.removeEventListener("keydown", on);
  }, [leave]);
  return (
    <nav className="focus-bar" aria-label="Lapozás a fejezetben">
      <button className="btn" onClick={() => before && open(before.id)} disabled={!before} title={before?.title}>Előző</button>
      <span className="focus-where" aria-live="polite"><b>{at + 1} / {leaves.length}</b> <span>{leaves[at].title}</span></span>
      <button className="btn primary" onClick={() => after && open(after.id)} disabled={!after} title={after?.title}>Következő</button>
      <button className="btn quiet" onClick={leave} title="Esc">Kilépés</button>
    </nav>
  );
}
