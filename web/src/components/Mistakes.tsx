import { useEffect, useState } from "react";
import { chapterLabel } from "../labels";
import { api } from "../api";
import { CodeLines } from "../highlight";
import { ago } from "../profile";
import { linkProps, navigate } from "../router";
import type { Mistake } from "../types";

/** The learner's own words about a mistake: writing the cause down is what makes it a lesson. */
export function LessonBox({ chapter, item, initial = "", onSaved }: { chapter: string; item: string; initial?: string; onSaved?: (text: string) => void }) {
  const [text, setText] = useState(initial);
  const [saved, setSaved] = useState(initial);
  const [error, setError] = useState("");
  const save = () =>
    api.saveLesson(chapter, item, text)
      .then(() => { setSaved(text); setError(""); onSaved?.(text); })
      .catch((e) => setError((e as Error).message));
  const id = `tanulsag-${chapter}-${item}`;
  return (
    <div className="lesson">
      <label htmlFor={id}>Mi volt a félreértés? Egy mondat elég, a saját szavaiddal.</label>
      <textarea id={id} rows={2} maxLength={4000} value={text} onChange={(e) => setText(e.target.value)} placeholder="Például: azt hittem, a / egész számot ad." />
      <div className="btn-row">
        <button className="btn small" onClick={save} disabled={text.trim() === saved.trim()}>Tanulság mentése</button>
        {saved && text === saved && <span className="small muted">Elmentve.{location.pathname !== "/hibaim" && <> Megtalálod a <a {...linkProps("/hibaim")}>Hibáim</a> oldalon.</>}</span>}
        {error && <span className="small" role="alert" style={{ color: "var(--red)" }}>Nem sikerült menteni: {error}</span>}
      </div>
    </div>
  );
}

const WHAT: Record<Mistake["kind"], string> = { check: "Ezt választottad", prediction: "Ezt jósoltad", exercise: "Ami nem sikerült", exam: "Ami nem sikerült", situation: "A hiba oka" };
const KIND: Record<Mistake["kind"], string> = { check: "Kérdés", prediction: "Jóslás", exercise: "Feladat", exam: "Vizsgafeladat", situation: "Új helyzet" };

/** How this mistake can be put right; reading the explanation is only the first step. */
function wayOut(m: Mistake): string {
  if (m.kind === "check" || m.kind === "prediction")
    return m.reviewable ? "Nézd át a magyarázatot. Az ismétlésben újra megkapod; akkor számít javítottnak, ha egy későbbi napon fejből jól válaszolsz." : "Nézd át a magyarázatot. Az ismétlésbe akkor kerül be, ha a fejezet egyik feladatát megoldottad.";
  if (!m.shown) return "Még nem nézted meg a megoldást: próbáld meg újra.";
  return "A megoldást már láttad, ezért egy másik feladattal mutathatod meg, hogy érted: egy későbbi napon, új adatokkal.";
}

export function Mistakes() {
  const [rows, setRows] = useState<Mistake[] | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { api.mistakes().then((d) => setRows(d.rows)).catch((e) => setError((e as Error).message)); }, []);
  if (error && !rows) return <div className="error-box">A hibáid nem tölthetők be: {error}</div>;
  if (!rows) return <div className="loading">Betöltés…</div>;
  const open = rows.filter((m) => !m.fixed);
  const fixed = rows.filter((m) => m.fixed);
  const practise = (m: Mistake) =>
    api.drawSituation(m.objectives[0]).then((d) => navigate(`/helyzetek/${d.situation}/${d.seed}`)).catch((e) => setError((e as Error).message));
  const row = (m: Mistake) => (
    <li key={`${m.chapter}-${m.item}`}>
      <p className="small muted">{KIND[m.kind]}, {chapterLabel(m.number)}, {ago(m.ts)}{m.times > 1 ? `, ${m.times} alkalommal` : ""}</p>
      <p className="mistake-title"><a {...linkProps(m.link)}>{m.label || m.item}</a></p>
      {m.code && <div className="cell"><CodeLines code={m.code} /></div>}
      {m.what.length > 0 && <p>{WHAT[m.kind]}: {m.what.join("; ")}</p>}
      {m.sure && !m.fixed && <p className="diagnosis">Biztos voltál a válaszodban. Ez félreértésre utalhat, ezért ezzel érdemes kezdeni.</p>}
      {m.fixed ? <p className="small"><span className="verdict ok">✓ Kijavítva</span> <span className="muted">{ago(m.fixed)}</span></p> : <p className="small muted">{wayOut(m)}</p>}
      {!m.fixed && m.shown && <button className="btn small" onClick={() => practise(m)}>Kérek hozzá egy feladatot</button>}
      <LessonBox chapter={m.chapter} item={m.item} initial={m.lesson} />
    </li>
  );
  return (
    <div className="dash review">
      <header>
        <h1>Hibáim</h1>
        <p className="dash-lede">Egy hiba megmutatja, mit érdemes újra elővenni. Keresd meg az okát, írd le a saját szavaiddal, aztán bizonyítsd be magadnak egy későbbi napon, hogy már megy.</p>
      </header>
      {error && <p className="small" role="alert" style={{ color: "var(--red)" }}>{error}</p>}
      {rows.length === 0 && <p>Még nincs feljegyzett hibád. Ide kerül, ha egy ellenőrző kérdésre, feladatra vagy új helyzetre rossz választ adsz. Az előteszt és a rövid próbák nem számítanak.</p>}
      {open.length > 0 && (
        <section className="pack" aria-labelledby="nyitott">
          <h2 id="nyitott">Javításra vár: {open.length}</h2>
          <ul className="mistakes">{open.map(row)}</ul>
        </section>
      )}
      {fixed.length > 0 && (
        <section className="pack" aria-labelledby="javitott">
          <h2 id="javitott">Kijavítva: {fixed.length}</h2>
          <details className="reveal" open={open.length === 0}>
            <summary>Amit már kijavítottál</summary>
            <ul className="mistakes reveal-body">{fixed.map(row)}</ul>
          </details>
        </section>
      )}
    </div>
  );
}
