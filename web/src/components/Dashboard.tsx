import { useEffect, useState } from "react";
import { api } from "../api";
import { linkProps } from "../router";
import type { Library, LibraryChapter } from "../types";
import { DataPanel } from "./DataPanel";
import { FeedbackOverview } from "./Feedback";

// done first, so the bar fills from the left as a chapter is verified
const STATE_ORDER = ["done", "stale", "in_progress", "failed", "planned", "not_available"];

function Unit({ c, seen }: { c: LibraryChapter; seen?: { items: number } }) {
  const states = Object.values(c.states);
  const done = states.filter((s) => s === "done").length;
  const body = (
    <>
      <span className="unit-num" aria-label={`${c.number}. fejezet`}>{c.number}</span>
      <span className="unit-title">{c.hu}<span className="unit-en">{c.en}</span></span>
      <span className="unit-meta">
        {seen && <span className="tag">{seen.items} elem gyakorolva</span>}
        <span className="unit-id" title="A fejezet azonosítója">{c.id}</span>
      </span>
      <span className="unit-bar" aria-label={`${done} / ${states.length} szempont kész`}>
        {[...states].sort((a, b) => STATE_ORDER.indexOf(a) - STATE_ORDER.indexOf(b)).map((s, k) => <i key={k} className={`st-${s}`} />)}
      </span>
    </>
  );
  return (
    <li className={c.available ? "unit open" : "unit"}>
      {c.available ? <a {...linkProps(`/olvaso/${c.id}`)}>{body}</a> : <div>{body}</div>}
    </li>
  );
}

export function Dashboard() {
  const [lib, setLib] = useState<Library | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { api.library().then(setLib).catch((e) => setError(String(e.message ?? e))); }, []);
  if (error) return <div className="error-box">A tananyag nem tölthető be: {error}</div>;
  if (!lib) return <div className="loading">Betöltés…</div>;

  const byId = new Map(lib.packs.flatMap((p) => p.chapters).map((c) => [c.id, c]));
  const inOrder = lib.stages.flatMap((s) => s.chapters).map((id) => byId.get(id)).filter((c): c is LibraryChapter => !!c);
  const available = inOrder.filter((c) => c.available);
  const saved = lib.summary.last_position;
  // a saved position counts only while its chapter can be opened
  const last = saved && available.some((c) => c.id === saved.chapter) ? saved : null;
  const lastChapter = last ? byId.get(last.chapter) : available[0];

  return (
    <div className="dash">
      <header className="dash-head">
        <h1>StackLab</h1>
        <p className="dash-lede">Programozás az alapoktól a megbízható AI-rendszerekig. A fejezetek egymásra épülnek: mindegyik csak arra támaszkodik, amit előtte megtanultál.</p>
        {lastChapter && (
          <a className="continue" {...linkProps(`/olvaso/${lastChapter.id}${last ? `#${last.anchor}` : ""}`)}>
            <span className="small muted">{last ? "Folytatás innen" : "Kezdés"}</span>
            <span className="continue-title">{lastChapter.number}. {lastChapter.hu}</span>
            <span className="small muted">{lastChapter.en}</span>
          </a>
        )}
        <dl className="dash-stats">
          <div><dt>Fejezet a tanulási úton</dt><dd>{inOrder.length}</dd></div>
          <div><dt>Olvasható most</dt><dd>{available.length}</dd></div>
          <div><dt>Gyakorolt fejezet</dt><dd>{Object.keys(lib.summary.chapters).length}</dd></div>
        </dl>
      </header>
      {available.length > 0 && (
        <section className="pack" aria-labelledby="pack-open">
          <h2 id="pack-open">Most olvasható</h2>
          <ol className="units">
            {available.map((c) => <Unit key={c.id} c={c} seen={lib.summary.chapters[c.id]} />)}
          </ol>
        </section>
      )}
      <FeedbackOverview />
      <DataPanel />
      <h2 className="dash-plan">A tanulási út</h2>
      <p className="muted dash-note">A számozás az ajánlott tanulási sorrend. Egy fejezet akkor nyílik meg, amikor elkészült és átment az ellenőrzésen; az elkészülés sorrendje ettől eltérhet.</p>
      {lib.stages.map((s, k) => (
        <section className="pack" key={s.id} aria-labelledby={`stage-${s.id}`}>
          <h2 id={`stage-${s.id}`}><span className="pack-id">{k + 1}. szakasz</span> {s.hu}</h2>
          <ol className="units">
            {s.chapters.map((id) => byId.get(id)).filter((c): c is LibraryChapter => !!c).map((c) => <Unit key={c.id} c={c} seen={lib.summary.chapters[c.id]} />)}
          </ol>
        </section>
      ))}
      {lib.threads.length > 0 && (
        <section className="pack threads" aria-labelledby="threads">
          <h2 id="threads">Programok, amelyek fejezetről fejezetre nőnek</h2>
          <ul className="thread-list">
            {lib.threads.map((t) => (
              <li key={t.id}>
                <b>{t.hu}</b>
                <span className="muted small"> {t.chapters.map((c) => byId.get(c)?.number).filter(Boolean).join(" → ")}. fejezet</span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
