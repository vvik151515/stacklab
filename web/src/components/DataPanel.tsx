import { useCallback, useEffect, useState } from "react";
import { api } from "../api";
import type { Backup } from "../types";

const REASON: Record<string, string> = { manual: "kézi mentés", auto: "napi automatikus mentés", "before-restore": "visszaállítás előtti állapot", "before-reset": "újrakezdés előtti állapot" };

function when(iso: string): string {
  return new Date(iso).toLocaleString("hu-HU", { year: "numeric", month: "long", day: "numeric", hour: "2-digit", minute: "2-digit" });
}

/** The learner's own data: backups of progress, saved code and assessments, all on this computer. */
export function DataPanel() {
  const [list, setList] = useState<Backup[] | null>(null);
  const [folder, setFolder] = useState("");
  const [status, setStatus] = useState("");
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => api.backups().then((r) => { setList(r.backups); setFolder(r.folder); }).catch((e) => setStatus(String(e.message ?? e))), []);
  useEffect(() => { void load(); }, [load]);

  const make = async () => {
    setBusy(true);
    try {
      const b = await api.makeBackup();
      setStatus(`Elmentve: ${when(b.created)}.`);
      await load();
    } catch (e) {
      setStatus(`Nem sikerült menteni: ${(e as Error).message}`);
    } finally {
      setBusy(false);
    }
  };

  const restore = async (b: Backup) => {
    if (!window.confirm(`Visszaállítod a ${when(b.created)} állapotot? A mostani állapotról előbb mentés készül, így ez is visszavonható.`)) return;
    setBusy(true);
    try {
      await api.restoreBackup(b.name);
      window.location.reload();
    } catch (e) {
      setStatus(`Nem sikerült visszaállítani: ${(e as Error).message}`);
      setBusy(false);
    }
  };

  return (
    <section className="pack data-panel" aria-labelledby="data-panel">
      <h2 id="data-panel">Mentések</h2>
      <p className="muted small">A haladásod, a mentett kódjaid és az értékeléseid csak ezen a gépen vannak. Naponta egyszer automatikus mentés készül; bármikor menthetsz kézzel is, és egy korábbi állapot visszaállítható.</p>
      <div className="btn-row">
        <button className="btn" onClick={make} disabled={busy}>Mentés most</button>
        <span className="small muted" role="status">{status}</span>
      </div>
      {list && list.length > 0 && (
        <details className="reveal">
          <summary>Mentések ({list.length})</summary>
          <ul className="reveal-body backup-list">
            {list.map((b) => (
              <li key={b.name}>
                <span>{when(b.created)}</span>
                <span className="small muted">{REASON[b.reason] ?? b.reason}; {b.counts.events ?? 0} esemény, {b.counts.feedback ?? 0} értékelés, {b.counts.code ?? 0} mentett kód</span>
                <button className="btn quiet" onClick={() => restore(b)} disabled={busy}>Visszaállítás</button>
              </li>
            ))}
          </ul>
          <p className="small muted">Mappa: <code>{folder}</code></p>
        </details>
      )}
    </section>
  );
}
