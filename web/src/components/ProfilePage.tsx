import { useEffect, useState } from "react";
import { api } from "../api";
import { useProfile } from "../profile";
import { linkProps } from "../router";
import type { Knowledge, Library } from "../types";
import { DataPanel } from "./DataPanel";
import { DocsPanel } from "./DocsPanel";
import { FeedbackOverview } from "./Feedback";

/** Everything the program keeps about one learner, and every way to save, move or forget it. */
export function ProfilePage() {
  const { profile, leave, refresh } = useProfile();
  const [lib, setLib] = useState<Library | null>(null);
  const [know, setKnow] = useState<Knowledge | null>(null);
  const [name, setName] = useState(profile.name);
  const [status, setStatus] = useState("");
  useEffect(() => { api.library().then(setLib).catch(() => setLib(null)); api.knowledge().then(setKnow).catch(() => setKnow(null)); }, []);

  const attempt = async (what: () => Promise<void>) => {
    try { await what(); } catch (e) { setStatus((e as Error).message); }
  };
  const rename = () => attempt(async () => { await api.renameProfile(profile.id, name); refresh(); setStatus("Átnevezve."); });
  const reset = (scope: "knowledge" | "everything", question: string) => {
    if (window.confirm(question)) void attempt(async () => { await api.reset({ scope }); window.location.reload(); });
  };
  const remove = () => {
    if (window.confirm(`Törlöd „${profile.name}” profilját? A kezdőképernyőn, a törölt profilok között még visszahozhatod.`))
      void attempt(async () => { await api.deleteProfile(profile.id); leave(); });
  };

  return (
    <div className="dash profile-page">
      <header className="profile-head">
        <h1>{profile.name}</h1>
        <button className="btn" onClick={leave}>Másik tanuló</button>
      </header>
      <KnowledgePanel know={know} />
      <Projects lib={lib} />
      <FeedbackOverview />
      <DataPanel />
      <DocsPanel />
      <section className="pack" aria-labelledby="move">
        <h2 id="move">Átvitel másik gépre</h2>
        <p className="muted small">A letöltött fájlban minden benne van, amit a profil őriz. A másik gépen a kezdőképernyőn a „Profil betöltése fájlból” gombbal veheted elő; ott új profil lesz belőle, meglévőt nem ír felül.</p>
        <a className="btn" href={api.profileExportUrl(profile.id)} download>Profil letöltése</a>
      </section>
      <section className="pack" aria-labelledby="again">
        <h2 id="again">Újrakezdés</h2>
        <p className="muted small">Egy feladatot a feladatnál, egy fejezetet a fejezet oldalsávjában állíthatsz alaphelyzetbe. Mindegyik előtt mentés készül, és a fenti mentések közül visszaállítható.</p>
        <dl className="again-list">
          <div>
            <dt>A tudásprofilom</dt>
            <dd>
              <p>A válaszaid, a feladatok eredményei és a tesztek törlődnek, a mérés elölről indul. A megírt kódjaid, a könyvjelződ, a jegyzeteid és az értékeléseid megmaradnak.</p>
              <button className="btn" onClick={() => reset("knowledge", "Törlöd mindazt, amiből a program a tudásodat becsüli? A kódjaid megmaradnak, és előtte mentés készül.")}>Tudásprofil törlése</button>
            </dd>
          </div>
          <div>
            <dt>Minden</dt>
            <dd>
              <p>Tiszta lap: a kódjaid, a könyvjelződ, a jegyzeteid és az értékeléseid is törlődnek. A profil neve és a korábbi mentések megmaradnak.</p>
              <button className="btn" onClick={() => reset("everything", "Teljesen tiszta lappal kezded újra? Minden haladásod, kódod, jegyzeted és értékelésed törlődik; előtte mentés készül.")}>Tiszta lap</button>
            </dd>
          </div>
        </dl>
      </section>
      <section className="pack" aria-labelledby="rename">
        <h2 id="rename">A profil neve</h2>
        <form className="btn-row" onSubmit={(e) => { e.preventDefault(); void rename(); }}>
          <input aria-labelledby="rename" value={name} maxLength={40} onChange={(e) => setName(e.target.value)} />
          <button className="btn" disabled={!name.trim() || name.trim() === profile.name}>Átnevezés</button>
          <button type="button" className="btn quiet danger" onClick={remove}>Profil törlése</button>
        </form>
        <p className="small" role="status">{status}</p>
      </section>
    </div>
  );
}

function KnowledgePanel({ know }: { know: Knowledge | null }) {
  if (!know) return null;
  const started = know.chapters.filter((c) => c.measured > 0);
  return (
    <section className="pack" aria-labelledby="knowledge">
      <h2 id="knowledge">Tudásszint</h2>
      {started.length === 0 ? (
        <p className="muted">Még nincs miből becsülni. Az első ellenőrző kérdések és feladatok után itt látod, melyik célt tudod már, és mi igényel még gyakorlást.</p>
      ) : (
        <>
          <p className="muted small">Minden célnál külön számít a megértés, az ismert feladat és az új helyzet. Eddig {know.mastered} elsajátítva, {know.measured - know.mastered} folyamatban, a teljes elérhető anyagban {know.sides} van.{know.lasting > 0 && ` Hetekkel később is ment: ${know.lasting} cél.`}</p>
          <ul className="knowledge">
            {started.map((c) => (
              <li key={c.id}>
                <a {...linkProps(`/olvaso/${c.id}`)}>{c.number ? `${c.number}. ` : ""}{c.hu}</a>
                <span className="know-bar" role="img" aria-label={`${c.mastered} elsajátítva, ${c.measured - c.mastered} folyamatban, összesen ${c.sides}`}>
                  <i className="k-mastered" style={{ flexGrow: c.mastered }} />
                  <i className="k-measured" style={{ flexGrow: c.measured - c.mastered }} />
                  <i style={{ flexGrow: c.sides - c.measured }} />
                </span>
                <span className="small muted">{c.mastered} / {c.sides}</span>
                {c.weak.length > 0 && <div className="small know-weak">Ezt érdemes átnézni:<ul>{c.weak.map((w) => <li key={w}>{w}</li>)}</ul></div>}
              </li>
            ))}
          </ul>
        </>
      )}
    </section>
  );
}

function Projects({ lib }: { lib: Library | null }) {
  if (!lib) return null;
  const chapters = new Map(lib.packs.flatMap((p) => p.chapters).map((c) => [c.id, c]));
  const mine = lib.threads
    .map((t) => ({ ...t, versions: lib.summary.projects.filter((v) => v.item === `project-${t.id}`).sort((a, b) => t.chapters.indexOf(a.chapter) - t.chapters.indexOf(b.chapter)) }))
    .filter((t) => t.versions.length > 0);
  return (
    <section className="pack" aria-labelledby="projects">
      <h2 id="projects">Projektjeid</h2>
      {mine.length === 0 ? (
        <p className="muted">A fejezetek végi projektekben egy-egy saját program nő fejezetről fejezetre. Amint elkezdesz egyet, itt jelennek meg a változatai.</p>
      ) : (
        <ul className="thread-list">
          {mine.map((t) => (
            <li key={t.id}>
              <b>{t.hu}</b>
              <span className="small"> {t.versions.map((v, k) => <span key={v.chapter}>{k > 0 && ", "}<a {...linkProps(`/olvaso/${v.chapter}#projekt-${t.id}`)}>{chapters.get(v.chapter)?.number ?? v.chapter}. fejezet</a></span>)}</span>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
