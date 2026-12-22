import { useCallback, useEffect, useState } from "react";
import { api } from "../api";
import type { DocsStatus } from "../types";

const mb = (bytes: number) => Math.round(bytes / 1_000_000);

/** The official Python documentation on this computer; it is downloaded only from here, when the learner asks for it. */
export function DocsPanel() {
  const [docs, setDocs] = useState<DocsStatus | null>(null);
  const [error, setError] = useState("");
  const load = useCallback(() => api.docs().then(setDocs).catch((e) => setError((e as Error).message)), []);
  useEffect(() => { void load(); }, [load]);
  useEffect(() => {
    if (!docs?.busy) return;
    const timer = window.setTimeout(load, 700);
    return () => window.clearTimeout(timer);
  }, [docs, load]);

  const act = (what: () => Promise<DocsStatus>) => { setError(""); what().then(setDocs).catch((e) => setError((e as Error).message)); };
  const remove = () => { if (window.confirm("Törlöd a letöltött dokumentációt? Később újra letöltheted.")) act(api.removeDocs); };

  return (
    <section className="pack" aria-labelledby="python-docs">
      <h2 id="python-docs">Python-dokumentáció</h2>
      <p className="muted small">
        A hivatalos, angol nyelvű leírás. A fejezetek forrásainak többsége ide mutat. Egyszer kell letölteni, utána internet nélkül is olvasható; a források ekkor a helyi példányt nyitják meg.
      </p>
      {docs && (docs.busy ? (
        <p role="status">Letöltés: {mb(docs.done)}{docs.total > 0 && ` / ${mb(docs.total)}`} MB…</p>
      ) : docs.installed ? (
        <div className="btn-row">
          <a className="btn" href={docs.pages} target="_blank" rel="noreferrer">Megnyitás</a>
          <button className="btn quiet" onClick={() => act(api.downloadDocs)}>Frissítés</button>
          <button className="btn quiet" onClick={remove}>Törlés</button>
          <span className="small muted">Python {docs.version}, {mb(docs.size)} MB</span>
        </div>
      ) : (
        <div className="btn-row">
          <button className="btn" onClick={() => act(api.downloadDocs)}>Letöltés a python.org oldalról</button>
          <span className="small muted">Kb. 50 MB letöltés, amelyhez most internet kell; a gépen 10 MB marad belőle.</span>
        </div>
      ))}
      {(error || docs?.error) && <p className="small" role="alert" style={{ color: "var(--red)" }}>{error || docs?.error}</p>}
    </section>
  );
}
