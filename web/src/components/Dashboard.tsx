import { useEffect, useState } from "react";
import { api } from "../api";
import { linkProps } from "../router";
import type { Library } from "../types";

const STATE_ORDER = ["verified", "draft", "stale", "missing"];

export function Dashboard() {
  const [lib, setLib] = useState<Library | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { api.library().then(setLib).catch((e) => setError(String(e.message ?? e))); }, []);
  if (error) return <div className="error-box">A tananyag nem tölthető be: {error}</div>;
  if (!lib) return <div className="loading">Betöltés…</div>;

  const all = lib.packs.flatMap((p) => p.chapters);
  const available = all.filter((c) => c.available);
  const saved = lib.summary.last_position;
  // a saved position counts only while its chapter can be opened
  const last = saved && available.some((c) => c.id === saved.chapter) ? saved : null;
  const lastChapter = last ? available.find((c) => c.id === last.chapter) : available[0];

  return (
    <div className="dash">
      <header className="dash-head">
        <h1>Tanoda</h1>
        <p className="dash-lede">Programozás az alapoktól a megbízható AI-rendszerekig. Minden példa lefut, minden állítás mögött ott a forrás.</p>
        {lastChapter && (
          <a className="continue" {...linkProps(`/olvaso/${lastChapter.id}${last ? `#${last.anchor}` : ""}`)}>
            <span className="small muted">{last ? "Folytatás innen" : "Kezdés"}</span>
            <span className="continue-title">{lastChapter.id}. {lastChapter.hu}</span>
            <span className="small muted">{lastChapter.en}</span>
          </a>
        )}
        <dl className="dash-stats">
          <div><dt>Egység a tervben</dt><dd>{all.length}</dd></div>
          <div><dt>Olvasható most</dt><dd>{available.length}</dd></div>
          <div><dt>Gyakorolt fejezet</dt><dd>{Object.keys(lib.summary.chapters).length}</dd></div>
        </dl>
      </header>
      {available.length > 0 && (
        <section className="pack" aria-labelledby="pack-open">
          <h2 id="pack-open">Most olvasható</h2>
          <ol className="units">
            {available.map((c) => (
              <li key={c.id} className="unit open">
                <a {...linkProps(`/olvaso/${c.id}`)}>
                  <span className="unit-id">{c.id}</span>
                  <span className="unit-title">{c.hu}<span className="unit-en">{c.en}</span></span>
                  <span className="unit-meta">
                    {lib.summary.chapters[c.id] && <span className="tag">{lib.summary.chapters[c.id].items} elem gyakorolva</span>}
                  </span>
                </a>
              </li>
            ))}
          </ol>
        </section>
      )}
      <h2 className="dash-plan">A teljes tanterv</h2>
      {lib.packs.map((p) => (
        <section className="pack" key={p.id} aria-labelledby={`pack-${p.id}`}>
          <h2 id={`pack-${p.id}`}><span className="pack-id">{p.id}</span> {p.hu}</h2>
          <ol className="units">
            {p.chapters.map((c) => {
              const seen = lib.summary.chapters[c.id];
              const states = Object.values(c.states);
              const verified = states.filter((s) => s === "verified").length;
              const body = (
                <>
                  <span className="unit-id">{c.id}</span>
                  <span className="unit-title">{c.hu}<span className="unit-en">{c.en}</span></span>
                  <span className="unit-meta">
                    {seen && <span className="tag">{seen.items} elem gyakorolva</span>}
                    <span className="unit-target" title="Ebben a kiadásban készül el">{c.target}</span>
                  </span>
                  <span className="unit-bar" aria-label={`${verified} / ${states.length} szempont igazolt`}>
                    {[...states].sort((a, b) => STATE_ORDER.indexOf(a) - STATE_ORDER.indexOf(b)).map((s, k) => <i key={k} className={`st-${s}`} />)}
                  </span>
                </>
              );
              return (
                <li key={c.id} className={c.available ? "unit open" : "unit"}>
                  {c.available ? <a {...linkProps(`/olvaso/${c.id}`)}>{body}</a> : <div>{body}</div>}
                </li>
              );
            })}
          </ol>
        </section>
      ))}
    </div>
  );
}
