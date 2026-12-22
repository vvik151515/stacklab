import { useEffect, useMemo, useRef, useState } from "react";
import { api } from "../api";
import { ChapterContext, article, params, slug, textOf } from "../chapter";
import { IconDoc, IconReset } from "../icons";
import type { Size, Theme } from "../prefs";
import { arrive } from "../quote";
import { linkProps } from "../router";
import type { AstNode, Chapter, GlossaryEntry } from "../types";
import { Blocks } from "./Blocks";
import { SectionFeedback, VerificationPanel, useFeedback } from "./Feedback";
import { ChapterTest, UnderstandingPanel, useAssessment } from "./Understanding";
import { NoteMarker, SectionNotes, useNotes } from "./Notes";
import type { Command } from "./Palette";
import { ChapterError, collect, useChapterData } from "./useChapterData";

interface Prefs { theme: Theme; setTheme: (t: Theme) => void; size: Size; setSize: (s: Size) => void }

const QA_STATE: Record<string, string> = { done: "rendben", failed: "hibás", draft: "vázlat", missing: "hiányzik", stale: "elavult", exempt: "nem vonatkozik rá", "not-applicable": "nem vonatkozik rá" };
const QA_DIM: Record<string, string> = {
  theory: "elmélet", prerequisites: "előismeretek", figures: "ábrák", code_examples: "kódpéldák", line_explanations: "soronkénti magyarázat",
  practice_examples: "gyakorlati példák", alternatives: "alternatívák", misconceptions: "tévhitek", exercises: "feladatok", solutions: "megoldások",
  quiz_exam: "kérdések és vizsga", projects: "projekt", case_analysis: "esetelemzés", glossary: "fogalomtár", source_verification: "forrásellenőrzés",
  self_study: "önálló tanulás", qa_report: "QA-jelentés", ladder: "gyakorlási létra",
};

export function Reader({ id, prefs, setCommands }: { id: string; prefs: Prefs; setCommands: (c: Command[]) => void }) {
  const { ctx, error } = useChapterData(id);
  const feedback = useFeedback(id);
  const assessment = useAssessment(id);
  const notes = useNotes(id);
  const [writing, setWriting] = useState<number | null>(null); // the note being written
  const [current, setCurrent] = useState("");
  const [tocOpen, setTocOpen] = useState(false);
  const restored = useRef(false);

  const sections = useMemo(
    () => (ctx ? collect(ctx.chapter.body, (n) => n.type === "heading" && n.attrs?.level === 2).map((h) => ({ text: textOf(h), anchor: slug(textOf(h)) })) : []),
    [ctx],
  );

  // Which section is on screen: the last h2 above the upper third of the viewport.
  useEffect(() => {
    if (!ctx) return;
    const on = () => {
      const hs = [...document.querySelectorAll<HTMLElement>("h2[data-section]")];
      let at = "";
      for (const h of hs) if (h.getBoundingClientRect().top < window.innerHeight / 3) at = h.dataset.section ?? "";
      setCurrent(at);
    };
    on();
    window.addEventListener("scroll", on, { passive: true });
    return () => window.removeEventListener("scroll", on);
  }, [ctx]);

  useEffect(() => {
    if (!ctx || !current) return;
    const t = window.setTimeout(() => api.savePosition(ctx.chapter.id, current).catch(() => undefined), 1200);
    return () => window.clearTimeout(t);
  }, [ctx, current]);

  useEffect(() => {
    if (!ctx || restored.current) return;
    restored.current = true;
    const target = location.hash.slice(1) || ctx.chapter.progress.position;
    if (target) jumpTo(target);
  }, [ctx]);

  // A link or a search result inside the chapter changes only the hash.
  useEffect(() => {
    const on = () => { if (location.pathname === `/olvaso/${id}` && location.hash) jumpTo(location.hash.slice(1)); };
    window.addEventListener("popstate", on);
    return () => window.removeEventListener("popstate", on);
  }, [id]);

  const commands = useMemo<Command[]>(() => {
    if (!ctx) return [];
    const jump = (el: string) => () => document.getElementById(el)?.scrollIntoView({ behavior: "smooth" });
    const out: Command[] = sections.map((s, k) => ({ id: `s-${s.anchor}`, group: "Rész", label: `${k + 1}. ${s.text}`, run: jump(s.anchor) }));
    for (const n of collect(ctx.chapter.body, (n) => n.type === "code" && n.attrs?.lang === "python" && Boolean(params(n).id)))
      out.push({ id: `c-${params(n).id}`, group: "Példa", label: params(n).id, run: jump(`kod-${params(n).id}`) });
    for (const n of collect(ctx.chapter.body, (n) => n.type === "directive" && ["exercise", "exam", "project"].includes(String(n.attrs?.name))))
      out.push({ id: `e-${params(n).id}`, group: "Feladat", label: `${params(n).id}: ${textOf(n).slice(0, 60)}`, run: jump(`feladat-${params(n).id}`) });
    // only the question: its list marks the right answer
    for (const n of collect(ctx.chapter.body, (n) => n.type === "directive" && n.attrs?.name === "check"))
      out.push({ id: `k-${params(n).id}`, group: "Kérdés", label: `${params(n).id}: ${textOf({ ...n, children: n.children?.filter((c) => c.type === "paragraph") }).slice(0, 60)}`, run: jump(`kerdes-${params(n).id}`) });
    return out;
  }, [ctx, sections]);
  useEffect(() => { setCommands(commands); return () => setCommands([]); }, [commands, setCommands]);

  if (error) return <ChapterError id={id} error={error} />;
  if (!ctx) return <div className="loading">A fejezet betöltése…</div>;
  const { chapter } = ctx;
  const meta = chapter.meta;
  const restart = async () => {
    if (!window.confirm("Elölről kezded ezt a fejezetet? A válaszaid, a kódjaid és a könyvjelződ ebben a fejezetben törlődnek, a jegyzeteid megmaradnak; előtte mentés készül.")) return;
    await api.reset({ scope: "chapter", chapter: chapter.id });
    history.replaceState(null, "", location.pathname);
    window.scrollTo(0, 0);
    location.reload();
  };
  const dims = Object.entries(chapter.qa?.dimensions ?? {});

  return (
    <ChapterContext.Provider value={ctx}>
      <div className="reader">
        <nav className={tocOpen ? "toc open" : "toc"} aria-label="A fejezet tartalma">
          <p className="toc-chapter">{chapter.path.number ?? chapter.id}. {meta.title ?? chapter.registry.hu}</p>
          <p className="toc-en">{meta.title_en ?? chapter.registry.en}</p>
          <button className="btn quiet toc-toggle" aria-expanded={tocOpen} onClick={() => setTocOpen((o) => !o)}>
            {tocOpen ? "Tartalom elrejtése" : "Tartalom és beállítások"}
          </button>
          <ol>
            {sections.map((s, k) => (
              <li key={s.anchor}>
                <a href={`#${s.anchor}`} aria-current={current === s.anchor ? "true" : undefined} onClick={(e) => { e.preventDefault(); document.getElementById(s.anchor)?.scrollIntoView({ behavior: "smooth" }); history.replaceState(null, "", `#${s.anchor}`); setTocOpen(false); }}>
                  <span className="num">{k + 1}</span>
                  <span>{s.text}</span>
                  {ctx.flags.has(s.anchor) && <span className="flagged" title="Megjelölted: nem érthető">●</span>}
                </a>
              </li>
            ))}
          </ol>
          <div className="toc-tools">
            <div className="row small muted">Betűméret</div>
            <div className="seg" role="group" aria-label="Betűméret">
              {(["s", "m", "l"] as const).map((s) => (
                <button key={s} aria-pressed={prefs.size === s} onClick={() => prefs.setSize(s)}>{s === "s" ? "Kisebb" : s === "m" ? "Normál" : "Nagyobb"}</button>
              ))}
            </div>
            <a className="btn quiet" href={api.exportUrl(chapter.id)} download><IconDoc /> Letöltés Word-fájlként</a>
            <a className="btn quiet" {...linkProps(`/munkafelulet/${chapter.id}`)}>Gyakorlás a munkafelületen</a>
            <button className="btn quiet" onClick={restart}><IconReset /> Fejezet elölről</button>
            <span className="small muted">Keresés és ugrás: <kbd>Ctrl</kbd> + <kbd>K</kbd></span>
          </div>
        </nav>
        <div className="page">
          <article className="article">
            <header className="chapter-head">
              <p className="chapter-id">
                {chapter.path.number ? `${chapter.path.number}. fejezet` : chapter.id}
                {chapter.path.stage && <span className="chapter-stage">{chapter.path.stage.hu}</span>}
              </p>
              <h1>{meta.title ?? chapter.registry.hu}</h1>
              <p className="chapter-en">{meta.title_en ?? chapter.registry.en}</p>
              <PathPanel chapter={chapter} />
              {meta.objectives && meta.objectives.length > 0 && (
                <section className="objectives">
                  <h2>A fejezet végére</h2>
                  <ul>{meta.objectives.map((o) => <li key={o.id}>{o.text}</li>)}</ul>
                </section>
              )}
              <VerificationPanel chapter={chapter} assessed={sections.filter((x) => feedback.entries[x.anchor]).length} sections={sections.length}>
                {dims.length > 0 && (
                  <ul className="small verification-dims">
                    {dims.map(([k, d]) => <li key={k}><span style={{ color: d.state === "done" ? "var(--green)" : "var(--red)" }}>{d.state === "done" ? "✓" : "✗"}</span> {QA_DIM[k] ?? k}: {QA_STATE[d.state] ?? d.state}</li>)}
                  </ul>
                )}
              </VerificationPanel>
              <UnderstandingPanel assessment={assessment.data} onOpen={assessment.reload} />
            </header>
            {assessment.data && <ChapterTest chapter={chapter} phase="pre" assessment={assessment.data} onDone={assessment.reload} />}
            {bySection(chapter.body.children ?? []).map((g, k) => (
              <div key={g.anchor ?? `lead-${k}`} data-sec={g.anchor ?? undefined} data-title={g.title}>
                <Blocks nodes={g.nodes} />
                {g.anchor && <SectionNotes section={g.anchor} title={g.title} api={notes} writing={writing} setWriting={setWriting} />}
                {g.anchor && <SectionFeedback section={g.anchor} title={g.title} entry={feedback.entries[g.anchor]} save={feedback.save} />}
              </div>
            ))}
            {assessment.data && <ChapterTest chapter={chapter} phase="post" assessment={assessment.data} onDone={assessment.reload} />}
            <SectionFeedback section="fejezet" title="Az egész fejezet" entry={feedback.entries.fejezet} save={feedback.save} whole />
            <Glossary terms={chapter.glossary} />
          </article>
          <aside className="margin" aria-hidden="true" />
        </div>
      </div>
      <NoteMarker notes={notes.notes} add={notes.add} onWrite={(n) => { setWriting(n); jumpTo(`jegyzet-${n}`); }} />
    </ChapterContext.Provider>
  );
}

/** Goes to an element of the chapter. Notes load after the text, so it waits for them a little. */
function jumpTo(anchor: string, tries = 20) {
  requestAnimationFrame(() => {
    const el = document.getElementById(anchor);
    if (el) arrive(anchor, el);
    else if (tries > 0) window.setTimeout(() => jumpTo(anchor, tries - 1), 100);
  });
}

/** The body split at its h2 headings, so each section can end with the learner's assessment. */
function bySection(nodes: AstNode[]): { anchor: string | null; title: string; nodes: AstNode[] }[] {
  const out: { anchor: string | null; title: string; nodes: AstNode[] }[] = [{ anchor: null, title: "", nodes: [] }];
  for (const n of nodes) {
    if (n.type === "heading" && n.attrs?.level === 2) out.push({ anchor: slug(textOf(n)), title: textOf(n), nodes: [] });
    out[out.length - 1].nodes.push(n);
  }
  return out.filter((g) => g.nodes.length > 0);
}

function Glossary({ terms }: { terms: Record<string, GlossaryEntry> }) {
  const list = Object.entries(terms);
  if (list.length === 0) return null;
  return (
    <section aria-labelledby="fogalomtar">
      <h2 id="fogalomtar">Fogalomtár</h2>
      <table>
        <thead><tr><th>Magyarul</th><th>Angolul</th><th>Jelentés</th></tr></thead>
        <tbody>
          {list.map(([t, g]) => (
            <tr key={t}><td><b>{g.hu ?? t}</b></td><td><i>{g.en}</i></td><td>{g.definition}</td></tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

/** Where the chapter sits on the learning path: what it builds on, what it teaches, which program it grows. */
function PathPanel({ chapter }: { chapter: Chapter }) {
  const { prerequisites, introduces, thread } = chapter.path;
  if (!prerequisites.length && !introduces.length && !thread) return null;
  return (
    <div className="path-panel">
      {prerequisites.length > 0 && (
        <div>
          <h2>Erre épül</h2>
          <ul>
            {prerequisites.map((p) => (
              <li key={p.id}>
                {p.available ? <a {...linkProps(`/olvaso/${p.id}`)}>{p.number}. {p.hu}</a> : <span>{p.number}. {p.hu}</span>}
              </li>
            ))}
          </ul>
          <p className="small muted">Ami ebből kell, azt a fejezet elején röviden átismétled.</p>
        </div>
      )}
      {prerequisites.length === 0 && (
        <div>
          <h2>Erre épül</h2>
          <p className="small">Semmilyen előismeretre: ez a kezdőpont.</p>
        </div>
      )}
      {introduces.length > 0 && (
        <div>
          <h2>Új ebben a fejezetben</h2>
          <ul className="construct-list">{introduces.map((c) => <li key={c.id}>{c.id.includes(":") ? <code>{c.label}</code> : <span>{c.label}</span>}</li>)}</ul>
        </div>
      )}
      {thread && (
        <div className="thread-note">
          <h2>A saját programod</h2>
          <p className="small">
            {thread.hu}. {thread.previous_number ? `${article(thread.previous_number) === "az" ? "Az" : "A"} ${thread.previous_number}. fejezetben írt változatból indulsz, és a fejezet végén továbbfejleszted.` : "Itt kezded el; a következő fejezetekben fokozatosan bővül."}
          </p>
          <p className="small muted">{thread.chapters.map((c) => (c.id === chapter.id ? `[${c.number}]` : c.number)).join(" → ")}</p>
        </div>
      )}
    </div>
  );
}
