import { useEffect, useRef, useState } from "react";
import { numbered } from "../labels";
import { api } from "../api";
import { Mark } from "../icons";
import { ago } from "../profile";
import type { ProfileInfo, ProfileList } from "../types";

/** The first screen: who is learning now. Choose, create, or bring back a profile from a file. */
export function Welcome({ data, onChoose, reload }: { data: ProfileList; onChoose: (p: ProfileInfo) => void; reload: () => Promise<void> }) {
  const [name, setName] = useState("");
  const [error, setError] = useState("");
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const file = useRef<HTMLInputElement>(null);
  const first = useRef<HTMLButtonElement>(null);
  const none = data.profiles.length === 0;
  useEffect(() => { first.current?.focus(); }, []);

  const act = async (what: () => Promise<void>) => {
    setBusy(true);
    setError("");
    setNote("");
    try {
      await what();
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  };
  const choose = (p: ProfileInfo) => act(async () => { await api.openProfile(p.id); onChoose(p); });
  const create = () => act(async () => { const p = await api.createProfile(name); await api.openProfile(p.id); await reload(); onChoose(p); });
  const load = (f: File) => act(async () => {
    const p = await api.importProfile(f);
    await reload();
    setNote(`Betöltve „${p.name}” néven. Válaszd ki a listából.`);
  });

  return (
    <main className="welcome">
      <h1 className="wordmark"><Mark />StackLab</h1>
      <h2>{none ? "Kezdjük egy profillal" : "Ki tanul most?"}</h2>
      {none && <p className="welcome-lede">A profil őrzi, hol tartasz, mit tudsz már, és milyen megoldásokat írtál. Csak ezen a gépen van meg, és bármikor átviheted egy másikra.</p>}
      {!none && (
        <ul className="learners">
          {data.profiles.map((p, k) => (
            <li key={p.id}>
              <button ref={k === 0 ? first : undefined} onClick={() => choose(p)} disabled={busy}>
                <span className="learner-name">{p.name}</span>
                <span className="learner-at">
                  {p.last_chapter ? numbered(p.last_chapter.number, p.last_chapter.hu) : "Még nem kezdett bele"}
                  {p.last_position && <span>, {ago(p.last_position.ts)}</span>}
                </span>
              </button>
            </li>
          ))}
        </ul>
      )}
      <form className="new-learner" onSubmit={(e) => { e.preventDefault(); void create(); }}>
        <label htmlFor="new-learner">{none ? "Hogy szólítsunk?" : "Új tanuló"}</label>
        <div className="btn-row">
          <input id="new-learner" value={name} maxLength={40} onChange={(e) => setName(e.target.value)} placeholder="Név vagy becenév" autoComplete="off" autoFocus={none} />
          <button className={none ? "btn primary" : "btn"} disabled={busy || !name.trim()}>Profil létrehozása</button>
        </div>
      </form>
      <div className="btn-row">
        <button className="btn quiet" onClick={() => file.current?.click()} disabled={busy}>Profil betöltése fájlból</button>
        <input ref={file} type="file" accept=".stacklab,.sqlite" hidden aria-label="Mentett profil" onChange={(e) => { const f = e.target.files?.[0]; e.target.value = ""; if (f) void load(f); }} />
      </div>
      <p className="welcome-status" role="status">{error ? <span className="bad">{error}</span> : note}</p>
      {data.deleted.length > 0 && (
        <details className="reveal">
          <summary>Törölt profilok ({data.deleted.length})</summary>
          <ul className="reveal-body backup-list">
            {data.deleted.map((p) => (
              <li key={p.id}>
                <span>{p.name}</span>
                <span className="btn-row">
                  <button className="btn quiet" disabled={busy} onClick={() => act(async () => { await api.undeleteProfile(p.id); await reload(); })}>Visszahozom</button>
                  <button className="btn quiet" disabled={busy} onClick={() => { if (window.confirm(`Végleg törlöd „${p.name}” minden adatát, a mentéseivel együtt? Ez nem vonható vissza.`)) void act(async () => { await api.purgeProfile(p.id); await reload(); }); }}>Végleges törlés</button>
                </span>
              </li>
            ))}
          </ul>
        </details>
      )}
      <p className="small muted welcome-foot">A profilok elkülönítik a tanulókat, de nem zárják el őket egymás elől: aki ezt a számítógép-fiókot használja, mindegyiket megnyithatja.</p>
    </main>
  );
}
