import { useState } from "react";
import { api } from "../api";
import { IconCheck } from "../icons";

/** An exercise done in the learner's own folder (ADR 0029): the app looks at a copy of it and changes nothing. */
export function FolderTask({ chapter, id, start, path, onPath, onCheck, busy, error }: {
  chapter: string;
  id: string;
  start: boolean;
  path: string;
  onPath: (path: string) => void;
  onCheck: () => void;
  busy: boolean;
  error: string;
}) {
  const [made, setMade] = useState("");
  const [problem, setProblem] = useState("");
  const [making, setMaking] = useState(false);
  const make = async () => {
    setMaking(true);
    setMade("");
    setProblem("");
    try {
      setMade((await api.startFolder(chapter, id, path)).folder);
    } catch (e) {
      setProblem(e instanceof Error ? e.message : String(e));
    } finally {
      setMaking(false);
    }
  };
  const empty = path.trim() === "";
  return (
    <form className="cell folder-task" onSubmit={(e) => { e.preventDefault(); if (!empty) onCheck(); }}>
      <label className="folder-path">
        <span>A projekted mappája</span>
        <input value={path} onChange={(e) => onPath(e.target.value)} placeholder="a mappa teljes elérési útja; a terminálban a pwd kiírja" spellCheck={false} autoComplete="off" />
      </label>
      <p className="small muted">Ezt a feladatot a saját szerkesztődben és terminálodban oldod meg. Az ellenőrzés a mappa másolatán fut, a fájljaidat nem módosítja.</p>
      <div className="cell-foot">
        <button type="submit" className="btn primary" disabled={busy || empty}><IconCheck /> {busy ? "Ellenőrzés…" : "A mappa ellenőrzése"}</button>
        {start && <button type="button" className="btn" onClick={make} disabled={making || empty}>{making ? "Készül…" : "Kiinduló mappa létrehozása itt"}</button>}
      </div>
      {made && <p className="small folder-note" role="status">Elkészült: <code>{made}</code>. Nyisd meg a szerkesztődben.</p>}
      {(problem || error) && <p className="small folder-note bad" role="alert">{problem || error}</p>}
    </form>
  );
}
