import { useMemo } from "react";
import { numbered } from "../labels";
import { ChapterContext, params } from "../chapter";
import { linkProps } from "../router";
import { Walkthrough } from "./Walkthrough";
import { ChapterError, collect, useChapterData } from "./useChapterData";

/** The request-path player: a chapter's step-by-step walkthroughs, one at a time, full width. */
export function Player({ id, item }: { id: string; item?: string }) {
  const { ctx, error } = useChapterData(id);
  const walks = useMemo(() => (ctx ? collect(ctx.chapter.body, (n) => n.type === "directive" && n.attrs?.name === "walkthrough" && params(n).kind !== "trace") : []), [ctx]);
  if (error) return <ChapterError id={id} error={error} />;
  if (!ctx) return <div className="loading">Betöltés…</div>;
  const current = walks.find((w) => params(w).id === item) ?? walks[0];
  return (
    <ChapterContext.Provider value={ctx}>
      <div className="player">
        <header className="ws-bar">
          <b>{numbered(ctx.chapter.path.number, ctx.chapter.meta.title ?? "")}: lépésenként</b>
          <nav className="seg" aria-label="Folyamatok">
            {walks.map((w) => (
              <a key={params(w).id} {...linkProps(`/lejatszo/${id}/${params(w).id}`)} aria-current={w === current ? "page" : undefined} className={w === current ? "on" : ""}>{params(w).title ?? params(w).id}</a>
            ))}
          </nav>
        </header>
        <div className="player-stage">{current ? <Walkthrough key={params(current).id} n={current} large /> : <p className="muted">Ebben a fejezetben nincs lejátszható folyamat.</p>}</div>
      </div>
    </ChapterContext.Provider>
  );
}
