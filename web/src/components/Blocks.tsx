import { type ReactNode, useId, useState } from "react";
import { theChapter } from "../labels";
import { api } from "../api";
import { isAttached, params, slug, textOf, useChapter } from "../chapter";
import { CodeLines } from "../highlight";
import { linkProps } from "../router";
import type { AstNode, Evidence } from "../types";
import { CodeCell } from "./CodeCell";
import { Compare } from "./Compare";
import { Terminal } from "./Terminal";
import { Exercise } from "./Exercise";
import { Flow } from "./Flow";
import { Prediction, Quiz } from "./Quiz";
import { TraceTable } from "./TraceTable";
import { Viz } from "../viz/Viz";
import { Walkthrough } from "./Walkthrough";

export function Inline({ nodes }: { nodes: AstNode[] }) {
  return <>{nodes.map((n, i) => <InlineNode key={i} n={n} />)}</>;
}

function InlineNode({ n }: { n: AstNode }) {
  const kids = n.children ?? [];
  switch (n.type) {
    case "text":
      return <>{n.text}</>;
    case "strong":
      return <strong><Inline nodes={kids} /></strong>;
    case "emphasis":
      return <em><Inline nodes={kids} /></em>;
    case "inline_code":
      return <code>{n.text}</code>;
    case "softbreak":
      return <>{" "}</>;
    case "hardbreak":
      return <br />;
    case "link": {
      const href = String(n.attrs?.href ?? "");
      if (href.startsWith("chapter:")) return <ChapterLink id={href.slice("chapter:".length)}><Inline nodes={kids} /></ChapterLink>;
      if (/^(example|task):/.test(href)) return <a href={href.replace("example:", "#kod-").replace("task:", "#feladat-")}><Inline nodes={kids} /></a>;
      const external = /^https?:/.test(href);
      return <a href={href} target={external ? "_blank" : undefined} rel={external ? "noreferrer" : undefined}><Inline nodes={kids} /></a>;
    }
    case "term":
      return <Term term={String(n.attrs?.term ?? n.text)} label={n.text ?? ""} />;
    case "image":
      return <span className="muted">[{n.text}]</span>;
    default:
      return <Inline nodes={kids} />;
  }
}

/** A chapter that is not written yet is named, but there is nothing to open. */
function ChapterLink({ id, children }: { id: string; children: ReactNode }) {
  const { chapter } = useChapter();
  return chapter.path.available.includes(id) ? <a {...linkProps(`/olvaso/${id}`)}>{children}</a> : <>{children}</>;
}

function Term({ term, label }: { term: string; label: string }) {
  const { chapter } = useChapter();
  const [open, setOpen] = useState(false);
  const id = useId();
  const g = chapter.glossary[term];
  if (!g) return <>{label}</>;
  return (
    <button
      type="button"
      className="term"
      aria-describedby={open ? id : undefined}
      onMouseEnter={() => setOpen(true)}
      onMouseLeave={() => setOpen(false)}
      onFocus={() => setOpen(true)}
      onBlur={() => setOpen(false)}
      onClick={() => setOpen((o) => !o)}
    >
      {label}
      {open && (
        <span className="pop" role="tooltip" id={id}>
          <strong>{g.hu ?? term}</strong>
          {g.en && <span className="en">angolul: {g.en}</span>}
          <span style={{ display: "block", marginTop: "0.35rem" }}>{g.definition}</span>
          {g.example && <span style={{ display: "block", marginTop: "0.35rem" }} className="muted">Példa: {g.example}</span>}
        </span>
      )}
    </button>
  );
}

export function Blocks({ nodes }: { nodes: AstNode[] }) {
  return <>{nodes.filter((n) => !isAttached(n)).map((n, i) => <Block key={i} n={n} />)}</>;
}

function Block({ n }: { n: AstNode }) {
  const kids = n.children ?? [];
  switch (n.type) {
    case "heading":
      return <Heading n={n} />;
    case "paragraph":
      return <p><Inline nodes={kids} /></p>;
    case "bullet_list":
      return <ul>{kids.map((li, i) => <li key={i}><ListItem n={li} /></li>)}</ul>;
    case "ordered_list":
      return <ol start={Number(n.attrs?.start ?? 1)}>{kids.map((li, i) => <li key={i}><ListItem n={li} /></li>)}</ol>;
    case "code":
      if (n.attrs?.lang === "stdin" || (n.attrs?.lang === "file" && params(n).for)) return null; // shown next to the program
      if (n.attrs?.lang === "terminal") return <Terminal node={n} />;
      if (n.attrs?.lang === "plan") return <div className="plan-pair"><pre>{n.text}</pre><Flow source={n.text ?? ""} lang="plan" /></div>;
      return n.attrs?.lang === "python" && params(n).id ? <CodeCell node={n} /> : <StaticCode n={n} />;
    case "table":
      return <Table n={n} />;
    case "directive":
      return <Directive n={n} />;
    case "thematic_break":
      return <hr />;
    case "blockquote":
      return <blockquote><Blocks nodes={kids} /></blockquote>;
    default:
      return <Blocks nodes={kids} />;
  }
}

function ListItem({ n }: { n: AstNode }) {
  const kids = n.children ?? [];
  if (kids.length === 1 && kids[0].type === "paragraph") return <Inline nodes={kids[0].children ?? []} />;
  return <Blocks nodes={kids} />;
}

const LANG_LABEL: Record<string, string> = { output: "Várt kimenet", stdin: "Bemenet (amit begépelsz)" };

function StaticCode({ n }: { n: AstNode }) {
  const lang = String(n.attrs?.lang ?? "");
  return (
    <div className="cell">
      {lang && lang !== "python" && <div className="cell-head"><span className="label">{lang === "file" ? `A futás után: ${params(n).name}` : LANG_LABEL[lang] ?? lang}</span></div>}
      <CodeLines code={n.text ?? ""} lang={lang} />
    </div>
  );
}

function Table({ n }: { n: AstNode }) {
  const parts = n.children ?? [];
  const cell = (c: AstNode, k: number) => {
    const Tag = c.attrs?.header ? "th" : "td";
    const align = (c.attrs?.align as "left" | "right" | "center" | undefined) ?? undefined;
    return <Tag key={k} style={align ? { textAlign: align } : undefined}><Inline nodes={c.children ?? []} /></Tag>;
  };
  return (
    <div style={{ overflowX: "auto" }}>
      <table>
        {parts.map((part, i) =>
          part.type === "table_head" ? (
            <thead key={i}>{(part.children ?? []).map((r, j) => <tr key={j}>{(r.children ?? []).map(cell)}</tr>)}</thead>
          ) : (
            <tbody key={i}>{(part.children ?? []).map((r, j) => <tr key={j}>{(r.children ?? []).map(cell)}</tr>)}</tbody>
          ),
        )}
      </table>
    </div>
  );
}

function Heading({ n }: { n: AstNode }) {
  const { flags, toggleFlag } = useChapter();
  const level = Number(n.attrs?.level ?? 2);
  const text = textOf(n);
  const anchor = slug(text);
  if (level === 1) return null; // the chapter head shows the title
  if (level === 2) {
    const flagged = flags.has(anchor);
    return (
      <h2 id={anchor} data-section={anchor}>
        <Inline nodes={n.children ?? []} />
        <button className="flag-btn" aria-pressed={flagged} onClick={() => toggleFlag(anchor)} title="Jelöld meg, ha ez a rész nem volt érthető">
          {flagged ? "Megjelölve: nem értem" : "Nem értem"}
        </button>
      </h2>
    );
  }
  const H = (level === 3 ? "h3" : "h4") as "h3" | "h4";
  return <H id={anchor}><Inline nodes={n.children ?? []} /></H>;
}

const LABEL: Record<string, string> = {
  prereq: "Előismeret",
  practice: "A gyakorlatban",
  case: "Eset",
  alternatives: "Alternatívák",
  misconception: "Tévhit",
  summary: "Összefoglalás",
  scenario: "Hibakeresési helyzet",
  exam: "Vizsgafeladat",
  project: "Projekt",
  "code-ref": "Kód a projektből",
  figure: "Ábra",
};
const PRACTICE_KIND: Record<string, string> = { sysadmin: "rendszerüzemeltetés", enterprise: "vállalati környezet", project: "projekt", lab: "labor" };

function Directive({ n }: { n: AstNode }) {
  const name = String(n.attrs?.name ?? "");
  const p = params(n);
  const kids = n.children ?? [];
  switch (name) {
    case "claim":
      return <Claim n={n} />;
    case "figure":
      return <Figure n={n} />;
    case "exercise":
      return <Exercise n={n} />;
    case "check":
      return <Quiz n={n} />;
    case "prediction":
      return <Prediction n={n} />;
    case "viz":
      return <Viz n={n} />;
    case "trace":
      return <TraceTable n={n} />;
    case "compare":
      return <Compare n={n} />;
    case "walkthrough":
      return <Walkthrough n={n} />;
    case "code-ref":
      return <CodeRefBox n={n} />;
    case "exam":
    case "project":
      return <Exercise n={n} />;
    case "concept":
      return <Parts n={n} kind="concept" title="Fogalom" />;
    case "worked":
      return <Parts n={n} kind="worked" title="Kidolgozott feladat: a gondolkodás menete" />;
    case "prereq":
      return <Prereq n={n} />;
    default: {
      const tag = name === "practice" ? PRACTICE_KIND[p.kind] ?? p.kind : undefined;
      return (
        <aside className={`box ${name}`} aria-label={LABEL[name] ?? name}>
          <div className="box-head">{LABEL[name] ?? name}{tag && <span className="tag">{tag}</span>}</div>
          <Blocks nodes={kids} />
        </aside>
      );
    }
  }
}

const EV_LABEL: Record<string, string> = {
  "external-doc": "Hivatalos forrás",
  "external-data": "Mért adat",
  run: "Lefuttatva",
  code: "A forráskódban",
  hand: "Kézi számítás",
};

function Claim({ n }: { n: AstNode }) {
  const { chapter } = useChapter();
  const [open, setOpen] = useState(false);
  const id = params(n).id;
  const evidence: Evidence[] = chapter.claims[id]?.evidence ?? [];
  const first = evidence[0];
  const kind = first?.type ?? "none";
  return (
    <div className="claim" id={`allitas-${id}`}>
      <div className="claim-text"><Blocks nodes={n.children ?? []} /></div>
      <button className={`stamp ev-${kind}`} onClick={() => setOpen((o) => !o)} aria-expanded={open}>
        <b>{first ? EV_LABEL[kind] ?? kind : "Nincs igazolva"}</b>
        <span>{first ? first.source ?? first.path ?? (first.example && chapter.names[first.example]) ?? first.note ?? "" : "Ehhez az állításhoz még nincs bizonyíték."}</span>
        {evidence.length > 1 && <span>+{evidence.length - 1} további bizonyíték</span>}
      </button>
      {open && (
        <div className="excerpt">
          {evidence.map((e, k) => (
            <div key={k} style={{ marginBottom: "0.6rem" }}>
              <div className="small muted">{EV_LABEL[e.type] ?? e.type}{e.checked && `, ellenőrizve: ${e.checked}`}{e.version && `, verzió: ${e.version}`}</div>
              {e.excerpt && <div>„{e.excerpt}”</div>}
              {e.note && <div>{e.note}</div>}
              {e.url && <SourceLink url={e.url} />}
              {e.example && <div className="small">A példa: <a href={`#kod-${e.example}`}>{chapter.names[e.example] ?? "a fejezetben"}</a></div>}
              {e.path && <div className="small"><code>{e.path}</code></div>}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

/** Opens the downloaded copy if the page is in it; the address on the web stays one click away. */
function SourceLink({ url }: { url: string }) {
  const shelf = useChapter().chapter.shelf;
  const web = <a className="small" href={url} target="_blank" rel="noreferrer">{url}</a>;
  if (!shelf || !url.startsWith(shelf.source)) return web;
  return <><a className="small" href={shelf.pages + url.slice(shelf.source.length)} target="_blank" rel="noreferrer">Megnyitás a letöltött dokumentációban</a><br />{web}</>;
}

function Figure({ n }: { n: AstNode }) {
  const { chapter } = useChapter();
  const p = params(n);
  return (
    <figure className="fig" id={p.id ? `abra-${p.id}` : undefined}>
      <img src={api.asset(chapter.id, p.src)} alt={p.alt ?? ""} loading="lazy" />
      <figcaption><Blocks nodes={n.children ?? []} /></figcaption>
    </figure>
  );
}

function CodeRefBox({ n }: { n: AstNode }) {
  const { chapter } = useChapter();
  const ref = chapter.code_refs[String(n.line)];
  const p = params(n);
  return (
    <aside className="box code-ref">
      <div className="box-head">
        Kód a projektből <span className="tag">{ref?.path ?? p.path}{ref?.start ? `, ${ref.start}–${ref.end}. sor` : ""}</span>
        {ref?.stale && <span className="tag" style={{ color: "var(--red)", borderColor: "var(--red)" }}>a kód azóta változott</span>}
      </div>
      {ref?.text ? <div className="cell" style={{ margin: "0 0 0.8rem" }}><CodeLines code={ref.text} /></div> : <p className="small" style={{ color: "var(--red)" }}>{ref?.error ?? "A kód nem érhető el."}</p>}
      <Blocks nodes={n.children ?? []} />
    </aside>
  );
}

/** A paragraph that opens with bold text starts a new part; the bold text is its label. */
function splitParts(kids: AstNode[]): { label: string; nodes: AstNode[] }[] {
  const parts: { label: string; nodes: AstNode[] }[] = [];
  for (const k of kids) {
    const inline = k.type === "paragraph" ? (k.children ?? []).flatMap((c) => (c.type === "inline" ? c.children ?? [] : [c])) : [];
    const firstAt = inline.findIndex((c) => !(c.type === "text" && !(c.text ?? "").trim()));
    const first = firstAt >= 0 ? inline[firstAt] : undefined;
    if (first?.type === "strong") {
      const rest = inline.slice(firstAt + 1);
      if (rest[0]?.type === "text") rest[0] = { ...rest[0], text: (rest[0].text ?? "").replace(/^\s+/, "") };
      parts.push({ label: textOf(first), nodes: rest.length ? [{ type: "paragraph", children: rest }] : [] });
    } else if (parts.length) parts[parts.length - 1].nodes.push(k);
    else parts.push({ label: "", nodes: [k] });
  }
  return parts;
}

function Parts({ n, kind, title }: { n: AstNode; kind: "concept" | "worked"; title: string }) {
  const p = params(n);
  const parts = splitParts(n.children ?? []);
  return (
    <section className={`parts ${kind}`} id={p.id ? `${kind}-${p.id}` : undefined} aria-label={title}>
      <div className="parts-head">
        {title}
        {p.title ? <b>{p.title}</b> : (p.covers ?? "").split(/\s+/).filter(Boolean).map((c) => <code key={c}>{c.replace(/^(bi|meth|mod):/, "")}</code>)}
      </div>
      <ol className="parts-list">
        {parts.map((x, k) => (
          <li key={k} className="part">
            {x.label && <h4 className="part-label">{x.label}</h4>}
            <div className="part-body"><Blocks nodes={x.nodes} /></div>
          </li>
        ))}
      </ol>
    </section>
  );
}

function Prereq({ n }: { n: AstNode }) {
  const { chapter } = useChapter();
  const id = params(n).chapter;
  const pre = chapter.path.prerequisites.find((x) => x.id === id);
  return (
    <aside className="box prereq" aria-label="Ismétlés">
      <div className="box-head">
        Ismétlés{pre ? (pre.number ? ` ${theChapter(pre.number)}ből` : " egy betétből") : ""}
        {pre && (pre.available ? <a className="tag" {...linkProps(`/olvaso/${pre.id}`)}>{pre.hu}</a> : <span className="tag">{pre.hu}</span>)}
      </div>
      <Blocks nodes={n.children ?? []} />
    </aside>
  );
}
