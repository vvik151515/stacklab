import { useEffect, useMemo, useRef, useState } from "react";
import { api } from "../api";
import { lookFor } from "../quote";
import { navigate } from "../router";
import type { Hit } from "../types";

export interface Command { id: string; label: string; group: string; run: () => void }

const KIND: Record<Hit["kind"], string> = { note: "Jegyzeted", term: "Fogalom", text: "Szöveg", example: "Példa", exercise: "Feladat" };
const fold = (s: string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

/** The matching words arrive between \u0002 and \u0003. */
function Marked({ text }: { text: string }) {
  return <>{text.split(/\u0002([^\u0003]*)\u0003/).map((s, k) => (k % 2 ? <mark key={k}>{s}</mark> : s))}</>;
}

/** Ctrl+K anywhere: search the chapters, the glossary and the notes, or jump and run a command. */
export function Palette({ open, setOpen, commands }: { open: boolean; setOpen: (o: boolean) => void; commands: Command[] }) {
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const [found, setFound] = useState<{ q: string; hits: Hit[]; loose: boolean; error?: string }>({ q: "", hits: [], loose: false });
  const input = useRef<HTMLInputElement>(null);
  const list = useRef<HTMLUListElement>(null);
  const back = useRef<Element | null>(null);

  useEffect(() => {
    const on = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); setOpen(!open); }
      if (e.key === "Escape" && open) setOpen(false);
    };
    window.addEventListener("keydown", on);
    return () => window.removeEventListener("keydown", on);
  }, [open, setOpen]);

  useEffect(() => {
    if (!open) return;
    back.current = document.activeElement;
    setQ("");
    setSel(0);
    input.current?.focus();
    return () => { if (back.current instanceof HTMLElement) back.current.focus({ preventScroll: true }); };
  }, [open]);

  const query = q.trim();
  const searchable = query.length > 1 || /^[^\p{L}\p{N}\s]$/u.test(query); // one letter finds everything, one sign (%) does not
  useEffect(() => {
    if (!open || !searchable) return;
    let stale = false;
    const t = window.setTimeout(() => {
      api.search(query)
        .then((r) => { if (!stale) { setFound({ q: query, ...r }); setSel(0); } })
        .catch((e) => { if (!stale) setFound({ q: query, hits: [], loose: false, error: String(e.message ?? e) }); });
    }, 120);
    return () => { stale = true; window.clearTimeout(t); };
  }, [open, query, searchable]);

  const jumps = useMemo(() => {
    if (!query) return commands.slice(0, 40);
    // the search covers examples and exercises; here they are found by their id only
    const byId = (c: Command) => ["Példa", "Feladat", "Kérdés"].includes(c.group);
    return commands.filter((c) => (byId(c) ? fold(c.label).startsWith(fold(query)) : fold(c.label).includes(fold(query)))).slice(0, 5);
  }, [commands, query]);
  const hits = searchable ? found.hits : [];
  const choose = (k: number) => {
    const h = hits[k - jumps.length];
    if (k >= jumps.length && !h) return;
    back.current = null; // the focus goes to the place found, not back
    setOpen(false);
    if (!h) return jumps[k].run();
    // a term is found by its name, everything else by the piece of text that was shown
    lookFor(h.anchor, h.kind === "term" ? `\u0002${h.title.replace(/ \([^)]*\)$/, "")}\u0003` : h.kind === "note" ? "" : h.snippet.replace(/^…|…$/g, ""));
    navigate(`/olvaso/${h.chapter}#${h.anchor}`);
  };

  // biome-ignore lint/correctness/useExhaustiveDependencies: the chosen row is looked up in the page
  useEffect(() => { list.current?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: "nearest" }); }, [sel]);
  if (!open) return null;
  const total = jumps.length + hits.length;
  const item = (k: number) => ({ id: `palette-${k}`, role: "option" as const, "aria-selected": k === sel, onMouseMove: () => setSel(k), onClick: () => choose(k) });
  return (
    // biome-ignore lint/a11y/noStaticElementInteractions lint/a11y/useKeyWithClickEvents: Esc closes it as well
    <div className="palette-back" onClick={() => setOpen(false)}>
      {/* biome-ignore lint/a11y/useKeyWithClickEvents: only keeps the click from closing the window */}
      <div className="palette" role="dialog" aria-modal="true" aria-label="Keresés" onClick={(e) => e.stopPropagation()}>
        <input
          ref={input}
          value={q}
          role="combobox"
          aria-expanded="true"
          aria-label="Keresés a fejezetekben, a fogalmakban és a jegyzeteidben"
          placeholder="Keresés: fogalom, kód, feladat, jegyzet…"
          onChange={(e) => { setQ(e.target.value); setSel(0); }}
          onKeyDown={(e) => {
            if (e.key === "ArrowDown") (setSel((s) => Math.min(total - 1, s + 1)), e.preventDefault());
            if (e.key === "ArrowUp") (setSel((s) => Math.max(0, s - 1)), e.preventDefault());
            if (e.key === "Enter") choose(sel);
            if (e.key === "Tab") e.preventDefault();
          }}
          aria-controls="palette-list"
          aria-activedescendant={total ? `palette-${sel}` : undefined}
        />
        {/* biome-ignore lint/a11y/noNoninteractiveElementToInteractiveRole: a list box, steered from the search field */}
        <ul id="palette-list" role="listbox" ref={list}>
          {jumps.map((c, k) => (
            <li key={c.id} {...item(k)}><span className="muted small">{c.group}</span> {c.label}</li>
          ))}
          {found.loose && hits.length > 0 && <li className="palette-say muted small" role="presentation">Pontosan ez a szó nem szerepel; ezek hasonlóak.</li>}
          {hits.map((h, k) => (
            <li key={`${h.chapter}-${h.anchor}-${h.title}`} className="hit" {...item(jumps.length + k)}>
              <span className="muted small">{KIND[h.kind]}{h.number ? `, ${h.number}. fejezet` : ""}{h.kind !== "term" && h.section ? `: ${h.section}` : ""}</span>
              {h.kind === "term" && <b>{h.title}</b>}
              <span className={h.kind === "example" ? "hit-text hit-code" : "hit-text"}><Marked text={h.snippet} /></span>
            </li>
          ))}
          {total === 0 && searchable && found.q === query && <li className="palette-say muted" role="presentation">{found.error ? `A keresés nem sikerült: ${found.error}` : "Nincs találat. Próbáld a szó elejével vagy egy rokon értelmű szóval."}</li>}
        </ul>
        <div className="palette-foot small muted">↑↓ választás, Enter ugrás, Esc bezárás</div>
      </div>
    </div>
  );
}
