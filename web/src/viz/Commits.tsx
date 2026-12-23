import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

type Id = "net" | "shape" | "featureTest" | "feature" | "fixTest" | "fix";
interface Piece { id: Id; kind: "program" | "teszt"; title: string; text: string }
/** A line of the program and when it is there: "shape&!feature" is after the reshaping, before the feature. */
interface Line { t: string; if?: string }

const holds = (rule: string | undefined, has: Set<Id>) =>
  !rule || rule.split("&").every((x) => (x.startsWith("!") ? !has.has(x.slice(1) as Id) : has.has(x as Id)));

/** What one commit shows to someone who looks at it later. The rules are checked against real runs in tests/test_viz.py. */
function judge(commit: Id[], before: Set<Id>) {
  const now = new Set([...before, ...commit]);
  const has = (id: Id) => commit.includes(id);
  const tests = [...now].filter((x) => x === "net" || x === "featureTest" || x === "fixTest");
  const red = (now.has("featureTest") && !now.has("feature")) || (now.has("fixTest") && !now.has("fix"));
  const changes = has("feature") || has("fix");
  const notes: string[] = [];
  if (red) notes.push("A teszt piros marad ebben a commitban. Aki ezt az állapotot veszi elő, nem tudja, mi a baj.");
  if (has("feature") && has("fix")) notes.push("Két külön kérés egy commitban: csak együtt vonhatók vissza.");
  if (has("shape") && changes) notes.push("A szerkezet és a működés egyszerre változott. Ha valami elromlik, nem tudod, melyik miatt.");
  if (has("shape") && !before.has("net")) notes.push("Az átalakítás előtt nem volt rögzítve a régi működés, így semmi nem mutatja, hogy tényleg ugyanaz maradt.");
  if (has("shape") && !changes && (has("featureTest") || has("fixTest"))) notes.push("Az átalakítás commitjában a teszt is változott. Változatlan teszt volna a bizonyíték.");
  if (has("net") && changes) notes.push("A régi működés rögzítése és a változás egy commitban van: utólag nem látszik, mi volt a régi.");
  if (has("feature") && !now.has("shape")) notes.push("Nem volt még közös hely, ezért a téli if két függvénybe is bekerült.");
  if ((has("feature") && !now.has("featureTest")) || (has("fix") && !now.has("fixTest"))) notes.push("A változáshoz nem tartozik teszteset.");
  if ((has("featureTest") && before.has("feature")) || (has("fixTest") && before.has("fix"))) notes.push("A teszteset a kód után érkezett, ezért nem derült ki, hogy nélküle elbukik-e.");
  const works = changes ? (has("feature") && has("fix") ? "új és javított" : has("feature") ? "új" : "javított") : "ugyanaz";
  return { works, test: tests.length === 0 ? "nincs" : red ? "piros" : "zöld", notes };
}

/** Building a history out of six pieces of work, then asking it the questions a history is for. */
export function Commits({ data }: VizProps) {
  const pieces = data.pieces as Piece[];
  const code = data.code as Line[];
  const [made, setMade] = useState<Id[][]>([]);
  const [picked, setPicked] = useState<Id[]>([]);
  const used = new Set(made.flat());
  const name = (id: Id) => pieces.find((p) => p.id === id)!.title;
  const toggle = (id: Id) => setPicked(picked.includes(id) ? picked.filter((x) => x !== id) : [...picked, id]);
  const commit = () => { setMade([...made, pieces.map((p) => p.id).filter((id) => picked.includes(id))]); setPicked([]); };
  const rows = made.map((ids, i) => ({ ids, ...judge(ids, new Set(made.slice(0, i).flat())) }));
  const all = used.size === pieces.length;

  const where = (id: Id) => made.findIndex((ids) => ids.includes(id));
  const after = (id: Id, i: number) => where(id) > i;
  const winter = where("feature");
  const lost = all ? made[winter].filter((id) => id !== "feature" && id !== "featureTest") : [];
  const clash = all && where("shape") >= winter && (after("shape", winter) || after("fix", winter));
  const same = where("net") < where("shape") && made[where("shape")]?.length === 1;
  const proven = where("fixTest") <= where("fix");

  return (
    <>
      <VizHead title={String(data.title ?? "Milyen commitokra bontanád?")} />
      <div className="viz-canvas cm">
        <div className="cm-pieces" role="group" aria-label="Elkészült darabok">
          {pieces.map((p) => (
            <button key={p.id} aria-pressed={picked.includes(p.id)} disabled={used.has(p.id)} onClick={() => toggle(p.id)}>
              <b>{p.title}</b><span>{p.text}</span><small>{used.has(p.id) ? `${where(p.id) + 1}. commitban` : p.kind}</small>
            </button>
          ))}
        </div>
        <ol className="cm-log" aria-live="polite">
          {rows.map((r, i) => (
            <li key={i} className={r.notes.length ? "wrong" : "right"}>
              <b>{i + 1}. commit: {r.ids.map(name).join(" + ")}</b>
              <span className="cm-facts">működés: {r.works}; teszt: {r.test}</span>
              {r.notes.map((x) => <span key={x}>{x}</span>)}
              {!r.notes.length && <span>Egy kérdésre felel, és külön ellenőrizhető.</span>}
            </li>
          ))}
        </ol>
        {!made.length && <p className="muted">Válaszd ki, mi kerüljön az első commitba, aztán nyomd meg a Commit gombot. Egy commitba több darab is mehet.</p>}
        {all && (
          <dl className="cm-ask">
            <dt>Az átalakítás után tényleg ugyanaz maradt a működés?</dt>
            <dd>{same ? "Igen, és meg is mutatható: a változatlan jellemző teszt előtte és utána is lefut." : "Lehet, de ebből az előzményből nem bizonyítható."}</dd>
            <dt>A januári hiba javítása bizonyított?</dt>
            <dd>{proven ? "Igen: az előző program az új teszteseten elbukik, a javított átmegy rajta." : "Nem: amikor a teszteset megérkezett, a hiba már nem volt meg."}</dd>
            <dt>A téli szabály mégsem kell. Mit visz magával a <code>git revert</code>?</dt>
            <dd>{lost.length ? `A téli szabállyal együtt ez is eltűnik: ${lost.map(name).join(", ")}.` : "Csak a téli szabályt."}{clash && " Ráadásul a programban ütközik, mert ugyanazokhoz a sorokhoz egy későbbi commit is hozzányúlt."}</dd>
          </dl>
        )}
        <details className="cm-code">
          <summary>A program ebben az állapotban</summary>
          <pre><code>{code.filter((l) => holds(l.if, used)).map((l) => l.t).join("\n")}</code></pre>
        </details>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn" disabled={!picked.length} onClick={commit}>Commit</button>
          <button className="btn quiet" disabled={!made.length} onClick={() => { setMade(made.slice(0, -1)); setPicked([]); }}>Utolsó vissza</button>
          <button className="btn quiet" disabled={!made.length && !picked.length} onClick={() => { setMade([]); setPicked([]); }}>Elölről</button>
          <span className="muted">{used.size} / {pieces.length} darab van commitban</span>
        </div>
      </div>
    </>
  );
}
