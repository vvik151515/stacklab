import { useEffect, useState } from "react";
import { api } from "../api";
import { Mark } from "../icons";
import { chapterLabel, numbered } from "../labels";
import { useShortRoute } from "../prefs";
import { linkProps } from "../router";
import { KnowBar } from "./KnowBar";
import { NextSteps } from "./NextSteps";
import type { Knowledge, Library, LibraryChapter } from "../types";

function Unit({ c, seen, own }: { c: LibraryChapter; seen?: { items: number }; own?: Knowledge["chapters"][number] }) {
  const body = (
    <>
      <span className="unit-num" role="img" aria-label={chapterLabel(c.number)}>{c.number ?? "+"}</span>
      <span className="unit-title">{c.hu}<span className="unit-en">{c.en}</span></span>
      <span className="unit-meta">
        {seen && <span className="tag">{seen.items} elem gyakorolva</span>}
      </span>
      {own && <KnowBar c={own} />}
    </>
  );
  return (
    <li className={c.available ? "unit open" : "unit"}>
      {c.available ? <a {...linkProps(`/olvaso/${c.id}`)}>{body}</a> : <div>{body}</div>}
    </li>
  );
}

/** The learning path as a stack: each stage rests on the ones below it. */
function PathStack({ lib, byId, now }: { lib: Library; byId: Map<string, LibraryChapter>; now: string | null }) {
  return (
    <nav aria-label="A tanulási út szakaszai">
      <ol className="path-stack">
        {lib.stages.map((s, k) => {
          const ready = s.chapters.filter((id) => byId.get(id)?.available).length;
          return (
            <li key={s.id} className={s.id === now ? "now" : ready > 0 ? "open" : ""}>
              <a href={`#stage-${s.id}`} aria-current={s.id === now ? "step" : undefined}>
                <span className="num">{k + 1}</span>
                <span>{s.hu}</span>
                <span className="count" title={`${ready} olvasható a szakasz ${s.chapters.length} fejezetéből`}>{ready} / {s.chapters.length}</span>
              </a>
            </li>
          );
        })}
      </ol>
      <p className="path-note">Alulról fölfelé épül. A sárga szakaszban tartasz, a számok az elkészült fejezeteket mutatják.</p>
    </nav>
  );
}

const OUTCOMES = [["plan", "Megtervezel"], ["build", "Megvalósítasz"], ["check", "Ellenőrzöd"], ["operate", "Üzemeltetsz"]] as const;

/** What a stage is for, and what the learner can do alone at its end. */
function StageGoal({ s }: { s: Library["stages"][number] }) {
  if (!s.goal) return null;
  return (
    <div className="stage-goal">
      <p>{s.goal}</p>
      <details>
        <summary>Mit tudsz a végére önállóan?</summary>
        <dl>
          {OUTCOMES.map(([key, label]) => s.outcomes[key] && <div key={key}><dt>{label}</dt><dd>{s.outcomes[key]}</dd></div>)}
        </dl>
      </details>
    </div>
  );
}

/** The shorter route: the same chapters, only those its stations need. */
function Route({ lib, inOrder, short, setShort }: { lib: Library; inOrder: LibraryChapter[]; short: boolean; setShort: (on: boolean) => void }) {
  let together = 0;
  return (
    <section className="route" aria-labelledby="route">
      <h3 id="route">Rövidebb út</h3>
      <p className="muted">Ugyanazok a fejezetek, ugyanabban a sorrendben, de csak azok, amelyek az állomások céljaihoz kellenek. A többi később is elvégezhető.</p>
      <ol>
        {lib.route.map((r) => {
          together += inOrder.filter((c) => c.station === r.id && c.number).length;
          return <li key={r.id}><b>{r.hu}:</b> <span>{r.goal}</span> <span className="small muted">Eddig összesen {together} fejezet.</span></li>;
        })}
      </ol>
      <label className="route-toggle"><input type="checkbox" checked={short} onChange={(e) => setShort(e.target.checked)} /> Lent csak a rövidebb út fejezetei látszanak</label>
    </section>
  );
}

export function Dashboard() {
  const [lib, setLib] = useState<Library | null>(null);
  const [know, setKnow] = useState<Knowledge | null>(null);
  const [error, setError] = useState("");
  const [short, setShort] = useShortRoute();
  useEffect(() => { api.library().then(setLib).catch((e) => setError(String(e.message ?? e))); }, []);
  // the list is useful without the bars too, so it does not wait for them
  useEffect(() => { api.knowledge().then(setKnow).catch(() => setKnow(null)); }, []);
  if (error) return <div className="error-box">A tananyag nem tölthető be: {error}</div>;
  if (!lib) return <div className="loading">Betöltés…</div>;

  const byId = new Map(lib.packs.flatMap((p) => p.chapters).map((c) => [c.id, c]));
  const own = new Map(know?.chapters.map((c) => [c.id, c]));
  const inOrder = lib.stages.flatMap((s) => s.chapters).map((id) => byId.get(id)).filter((c): c is LibraryChapter => !!c);
  const available = inOrder.filter((c) => c.available);
  const saved = lib.summary.last_position;
  // a saved position counts only while its chapter can be opened
  const last = saved && available.some((c) => c.id === saved.chapter) ? saved : null;
  const lastChapter = last ? byId.get(last.chapter) : available[0];

  return (
    <div className="dash">
      <header className="dash-head">
        <div className="dash-intro">
        <h1 className="wordmark"><Mark />StackLab</h1>
        <p className="dash-lede">Programozás az alapoktól a megbízható AI-rendszerekig. A fejezetek egymásra épülnek: mindegyik csak arra támaszkodik, amit előtte megtanultál.</p>
        {lastChapter && (
          <a className="continue" {...linkProps(`/olvaso/${lastChapter.id}${last ? `#${last.anchor}` : ""}`)}>
            <span className="small muted">{last ? "Itt tartasz, folytasd" : "Kezdés"}</span>
            <span className="continue-title">{numbered(lastChapter.number, lastChapter.hu)}</span>
            <span className="small muted">{lastChapter.en}</span>
          </a>
        )}
        </div>
        <PathStack lib={lib} byId={byId} now={lastChapter?.stage ?? null} />
      </header>
      <NextSteps skipChapter={lastChapter?.id} />
      {available.length > 0 && (
        <section className="pack" aria-labelledby="pack-open">
          <h2 id="pack-open">Most olvasható</h2>
          {know && <p className="muted bar-key">A sáv a saját haladásod a fejezet céljaiban: <i className="k-mastered" /> elsajátítva, <i className="k-measured" /> folyamatban.</p>}
          <ol className="units">
            {available.map((c) => <Unit key={c.id} c={c} seen={lib.summary.chapters[c.id]} own={own.get(c.id)} />)}
          </ol>
        </section>
      )}
      <h2 className="dash-plan">A tanulási út</h2>
      <p className="muted dash-note">A számozás az ajánlott tanulási sorrend. Egy fejezet akkor nyílik meg, amikor elkészült és átment az ellenőrzésen; az elkészülés sorrendje ettől eltérhet.</p>
      {lib.route.length > 0 && <Route lib={lib} inOrder={inOrder} short={short} setShort={setShort} />}
      {lib.stages.map((s, k) => ({ s, k, units: s.chapters.map((id) => byId.get(id)).filter((c): c is LibraryChapter => !!c && (!short || !!c.station)) })).filter((x) => x.units.length > 0).map(({ s, k, units }) => (
        <section className="pack" key={s.id} aria-labelledby={`stage-${s.id}`}>
          <h2 id={`stage-${s.id}`}><span className="pack-id">{k + 1}. szakasz</span> {s.hu}</h2>
          <StageGoal s={s} />
          <ol className="units">
            {units.map((c) => <Unit key={c.id} c={c} seen={lib.summary.chapters[c.id]} own={own.get(c.id)} />)}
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
