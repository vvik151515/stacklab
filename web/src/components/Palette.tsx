import { useEffect, useMemo, useRef, useState } from "react";

export interface Command { id: string; label: string; group: string; run: () => void }

/** Ctrl+K: jump to a section, example, exercise or term, or run a command. */
export function Palette({ commands }: { commands: Command[] }) {
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const input = useRef<HTMLInputElement>(null);
  useEffect(() => {
    const on = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setOpen((o) => !o);
        setQ("");
        setSel(0);
      }
      if (e.key === "Escape") setOpen(false);
    };
    window.addEventListener("keydown", on);
    return () => window.removeEventListener("keydown", on);
  }, []);
  useEffect(() => { if (open) input.current?.focus(); }, [open]);
  const fold = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const list = useMemo(() => commands.filter((c) => fold(`${c.group} ${c.label}`).includes(fold(q))).slice(0, 40), [commands, q]);
  if (!open) return null;
  const choose = (c: Command | undefined) => { if (c) { setOpen(false); c.run(); } };
  return (
    <div className="palette-back" onClick={() => setOpen(false)}>
      <div className="palette" role="dialog" aria-label="Ugrás" onClick={(e) => e.stopPropagation()}>
        <input
          ref={input}
          value={q}
          placeholder="Ugrás: fejezetrész, példa, feladat, fogalom…"
          onChange={(e) => { setQ(e.target.value); setSel(0); }}
          onKeyDown={(e) => {
            if (e.key === "ArrowDown") (setSel((s) => Math.min(list.length - 1, s + 1)), e.preventDefault());
            if (e.key === "ArrowUp") (setSel((s) => Math.max(0, s - 1)), e.preventDefault());
            if (e.key === "Enter") choose(list[sel]);
          }}
          aria-controls="palette-list"
        />
        <ul id="palette-list" role="listbox">
          {list.map((c, k) => (
            <li key={c.id} role="option" aria-selected={k === sel} onMouseEnter={() => setSel(k)} onClick={() => choose(c)}>
              <span className="muted small">{c.group}</span> {c.label}
            </li>
          ))}
          {list.length === 0 && <li className="muted">Nincs találat.</li>}
        </ul>
        <div className="palette-foot small muted">↑↓ választás · Enter ugrás · Esc bezárás</div>
      </div>
    </div>
  );
}
