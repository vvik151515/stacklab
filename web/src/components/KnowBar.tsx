import type { Knowledge } from "../types";

/** How far the learner is in the objectives of one chapter. */
export function KnowBar({ c }: { c: Knowledge["chapters"][number] }) {
  return (
    <span className="know-bar" role="img" aria-label={`${c.mastered} elsajátítva, ${c.measured - c.mastered} folyamatban, összesen ${c.sides}`}>
      <i className="k-mastered" style={{ flexGrow: c.mastered }} />
      <i className="k-measured" style={{ flexGrow: c.measured - c.mastered }} />
      <i style={{ flexGrow: c.sides - c.measured }} />
    </span>
  );
}
