import { useCallback, useEffect, useRef, useState } from "react";
import { api } from "../api";
import { type Picked, locate, paint, picked } from "../quote";
import { linkProps } from "../router";
import type { Note, NoteListed } from "../types";

// The learner's own notes and highlights (ADR 0023). They stand at the end of the
// section they belong to, and stay in the learner database on this computer.

const TEXT_MAX = 4000;
const QUOTE_MAX = 1000;

export function useNotes(chapter: string) {
  const [notes, setNotes] = useState<Note[]>([]);
  useEffect(() => { api.notes(chapter).then((r) => setNotes(r.notes)).catch(() => setNotes([])); }, [chapter]);
  const add = useCallback(async (body: { section: string; title: string; quote?: string; nth?: number; text?: string }) => {
    const row = await api.addNote({ chapter, ...body });
    setNotes((old) => [...old, row]);
    return row;
  }, [chapter]);
  const edit = useCallback(async (id: number, text: string) => {
    const row = await api.editNote(id, text);
    setNotes((old) => old.map((n) => (n.id === id ? row : n)));
  }, []);
  const remove = useCallback(async (id: number) => {
    await api.deleteNote(id);
    setNotes((old) => old.filter((n) => n.id !== id));
  }, []);
  return { notes, add, edit, remove };
}
export type NotesApi = ReturnType<typeof useNotes>;

const rangeOf = (n: Note) => {
  const root = n.quote ? document.querySelector(`[data-sec="${CSS.escape(n.section)}"]`) : null;
  return root && locate(root, n.quote, n.nth);
};

/** Shows the marked passages in the text, and offers to mark the current selection. */
export function NoteMarker({ notes, add, onWrite }: { notes: Note[]; add: NotesApi["add"]; onWrite: (id: number) => void }) {
  const [at, setAt] = useState<Picked | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const frame = requestAnimationFrame(() => paint("note", notes.map(rangeOf).filter((r) => r !== null)));
    return () => cancelAnimationFrame(frame);
  }, [notes]);
  useEffect(() => () => paint("note", []), []);

  useEffect(() => {
    let timer = 0;
    const on = () => {
      window.clearTimeout(timer);
      timer = window.setTimeout(() => { setError(""); setAt(picked()); }, 250);
    };
    document.addEventListener("selectionchange", on);
    return () => { window.clearTimeout(timer); document.removeEventListener("selectionchange", on); };
  }, []);

  if (!at) return null;
  const save = async (write: boolean) => {
    try {
      const row = await add({ section: at.section, title: at.title, quote: at.quote, nth: at.nth });
      window.getSelection()?.removeAllRanges();
      setAt(null);
      if (write) onWrite(row.id);
    } catch (e) {
      setError(`Nem sikerült menteni: ${(e as Error).message}`);
    }
  };
  const style = { top: at.bottom + 8, left: Math.max(8, Math.min(at.right - 60, window.innerWidth - 230)) };
  return (
    <div className="note-tools" style={style} role="toolbar" aria-label="A kijelölt szöveg" onMouseDown={(e) => e.preventDefault()}>
      {error ? <span className="small">{error}</span> : at.quote.length > QUOTE_MAX ? (
        <span className="small">Ehhez túl hosszú: jelölj ki rövidebb részt.</span>
      ) : (
        <>
          <button className="btn quiet" onClick={() => save(false)}>Kiemelés</button>
          <button className="btn quiet" onClick={() => save(true)}>Jegyzet hozzá</button>
        </>
      )}
    </div>
  );
}

/** The notes of a section, at its end. */
export function SectionNotes({ section, title, api: all, writing, setWriting }: { section: string; title: string; api: NotesApi; writing: number | null; setWriting: (id: number | null) => void }) {
  const [fresh, setFresh] = useState(false);
  const mine = all.notes.filter((n) => n.section === section);
  return (
    <aside className="notes" aria-label={`Jegyzeteid: ${title}`}>
      {mine.length > 0 && (
        <ul>
          {mine.map((n) => (
            <li key={n.id} id={`jegyzet-${n.id}`}>
              {n.quote && <Quote note={n} />}
              {writing === n.id ? (
                <NoteForm start={n.text} optional={Boolean(n.quote)} save={(text) => all.edit(n.id, text)} close={() => setWriting(null)} />
              ) : (
                <>
                  {n.text && <p className="note-text">{n.text}</p>}
                  <div className="btn-row">
                    <button className="btn quiet" onClick={() => setWriting(n.id)}>{n.text ? "Szerkesztés" : "Jegyzet hozzá"}</button>
                    <button className="btn quiet" onClick={() => { if (!n.text || window.confirm("Törlöd ezt a jegyzetet?")) void all.remove(n.id); }}>Törlés</button>
                  </div>
                </>
              )}
            </li>
          ))}
        </ul>
      )}
      {fresh ? (
        <NoteForm start="" save={(text) => all.add({ section, title, text })} close={() => setFresh(false)} />
      ) : (
        <button className="btn quiet" onClick={() => setFresh(true)}>Jegyzet írása ehhez a részhez</button>
      )}
    </aside>
  );
}

function Quote({ note }: { note: Note }) {
  const [lost, setLost] = useState(false);
  useEffect(() => { setLost(!rangeOf(note)); }, [note]);
  const show = () => {
    const range = rangeOf(note);
    if (range) window.scrollTo({ top: window.scrollY + range.getBoundingClientRect().top - window.innerHeight / 3, behavior: "smooth" });
  };
  if (lost) return <blockquote>{note.quote}<span className="small muted note-lost">Ez a mondat azóta megváltozott a fejezetben, ezért a szövegben nincs kiemelve.</span></blockquote>;
  return <blockquote><button onClick={show} title="Ugrás a kiemelt szöveghez">{note.quote}</button></blockquote>;
}

function NoteForm({ start, save, close, optional = false }: { start: string; save: (text: string) => Promise<unknown>; close: () => void; optional?: boolean }) {
  const [text, setText] = useState(start);
  const [error, setError] = useState("");
  const pending = useRef<string | null>(null); // typed but not saved yet
  const field = useRef<HTMLTextAreaElement>(null);
  const latest = useRef(save);
  latest.current = save;
  useEffect(() => { field.current?.focus(); }, []);
  // leaving the chapter must not lose what was typed
  useEffect(() => () => { if (pending.current?.trim()) void latest.current(pending.current).catch(() => undefined); }, []);
  const can = optional || Boolean(text.trim());
  const send = async () => {
    if (!can) return;
    const unsent = pending.current;
    pending.current = null;
    try { await save(text); close(); } catch (e) { pending.current = unsent; setError(`Nem sikerült menteni: ${(e as Error).message}`); }
  };
  const cancel = () => { pending.current = null; close(); };
  return (
    <div className="note-form">
      <textarea
        ref={field}
        aria-label="A jegyzet szövege"
        value={text}
        rows={3}
        maxLength={TEXT_MAX}
        placeholder="Írd le a saját szavaiddal, mit jelent, vagy mire kérdeznél rá."
        onChange={(e) => { setText(e.target.value); pending.current = e.target.value; }}
        onKeyDown={(e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); void send(); } if (e.key === "Escape" && text === start) cancel(); }}
      />
      <div className="btn-row">
        <button className="btn primary" onClick={send} disabled={!can}>Mentés</button>
        <button className="btn quiet" onClick={cancel}>Mégse</button>
        <span className="small muted" role="status">{error || "Ctrl+Enter: mentés"}</span>
      </div>
    </div>
  );
}

/** Every note along the learning path, with a copy to take along. */
export function NotesPage() {
  const [data, setData] = useState<{ notes: NoteListed[]; text: string } | null>(null);
  const [status, setStatus] = useState("");
  useEffect(() => { api.allNotes().then(setData).catch((e) => setStatus(String(e.message ?? e))); }, []);
  const chapters = new Map<string, NoteListed[]>();
  for (const n of data?.notes ?? []) chapters.set(n.chapter, [...(chapters.get(n.chapter) ?? []), n]);
  const copy = async () => {
    try { await navigator.clipboard.writeText(data?.text ?? ""); setStatus("Kimásolva, Markdown formátumban."); }
    catch { setStatus("A vágólap nem érhető el. Töltsd le inkább fájlként."); }
  };
  const download = () => {
    const url = URL.createObjectURL(new Blob([data?.text ?? ""], { type: "text/markdown" }));
    const a = Object.assign(document.createElement("a"), { href: url, download: "jegyzetek.md" });
    a.click();
    URL.revokeObjectURL(url);
  };
  return (
    <div className="dash notes-page">
      <header className="profile-head"><h1>Jegyzetek</h1></header>
      {data && data.notes.length === 0 && (
        <p>Még nincs jegyzeted. Jelölj ki egy mondatot egy fejezetben, és válaszd a „Kiemelés” vagy a „Jegyzet hozzá” gombot; egy egész részhez a végén írhatsz jegyzetet.</p>
      )}
      {data && data.notes.length > 0 && (
        <div className="btn-row notes-take">
          <button className="btn" onClick={copy}>Másolás</button>
          <button className="btn" onClick={download}>Letöltés fájlként</button>
          <span className="small muted">Keresni a <kbd>Ctrl</kbd> + <kbd>K</kbd> keresővel tudsz bennük.</span>
        </div>
      )}
      <p className="small" role="status">{status}</p>
      {[...chapters].map(([id, list]) => (
        <section key={id} className="pack" aria-labelledby={`n-${id}`}>
          <h2 id={`n-${id}`}>{list[0].number ? `${list[0].number}. ` : ""}{list[0].chapter_hu}</h2>
          <ul className="notes-list">
            {list.map((n) => (
              <li key={n.id}>
                <a className="small" {...linkProps(`/olvaso/${n.chapter}#jegyzet-${n.id}`)}>{n.title}</a>
                {n.quote && <blockquote>{n.quote}</blockquote>}
                {n.text && <p className="note-text">{n.text}</p>}
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
