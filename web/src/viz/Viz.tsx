import { params } from "../chapter";
import type { AstNode } from "../types";
import { Blocks } from "../components/Blocks";
import { Sampling } from "./Sampling";
import { Terminal } from "./Terminal";
import { Bpe } from "./Bpe";
import { JsonScan } from "./JsonScan";
import { Bits } from "./Bits";
import { Encoding } from "./Encoding";
import { NextWord } from "./NextWord";
import { Signature } from "./Signature";
import { Grammar } from "./Grammar";
import { NumberLine } from "./NumberLine";
import { Parts } from "./Parts";
import { GitBoard } from "./GitBoard";
import { CaseLab } from "./CaseLab";
import { Probe } from "./Probe";
import { Commits } from "./Commits";
import { Review } from "./Review";
import { ExcClimb } from "./ExcClimb";
import { FileCursor } from "./FileCursor";
import { Clocks } from "./Clocks";
import { JsonPath } from "./JsonPath";

export interface VizProps { data: Record<string, unknown>; id: string }

const KINDS: Record<string, { title: string; C: (p: VizProps) => React.ReactNode }> = {
  sampling: { title: "Mintavételezés: hőmérséklet, top-k, top-p", C: Sampling },
  tokenizer: { title: "Tokenizálás: így tanul a BPE", C: Bpe },
  jsonscan: { title: "Így olvassa a JSON-értelmező a szöveget", C: JsonScan },
  bits: { title: "Kapcsolgasd a biteket", C: Bits },
  encoding: { title: "Szövegből bájt", C: Encoding },
  nextword: { title: "Te választod a következő szót", C: NextWord },
  terminal: { title: "Szimulált terminál", C: Terminal },
  signature: { title: "Melyik érték hová kerül?", C: Signature },
  grammar: { title: "Megfelel a nyelvtannak?", C: Grammar },
  numberline: { title: "Melyik szám fér bele?", C: NumberLine },
  parts: { title: "Szedd részekre a mondatot", C: Parts },
  gitboard: { title: "A Git három helye", C: GitBoard },
  caselab: { title: "Mennyit fog meg a készleted?", C: CaseLab },
  probe: { title: "Melyik lépés rontotta el?", C: Probe },
  review: { title: "Melyik mondathoz melyik sor tartozik?", C: Review },
  excclimb: { title: "Meddig jut a hiba?", C: ExcClimb },
  clocks: { title: "Egy pillanat, több óra", C: Clocks },
  jsonpath: { title: "Merre van az érték?", C: JsonPath },
  filecursor: { title: "Hol tart a fájl?", C: FileCursor },
  commits: { title: "Milyen commitokra bontanád?", C: Commits },
};

/** A visualisation reads its settings from a ```json block; the rest of the directive is its written description. */
export function Viz({ n }: { n: AstNode }) {
  const p = params(n);
  const kids = n.children ?? [];
  const dataNode = kids.find((c) => c.type === "code" && c.attrs?.lang === "json");
  let data: Record<string, unknown> = {};
  let error = "";
  try {
    data = dataNode ? JSON.parse(dataNode.text ?? "{}") : {};
  } catch (e) {
    error = String(e);
  }
  const kind = KINDS[p.kind];
  return (
    <section className="viz" id={p.id ? `abra-${p.id}` : undefined} aria-label={kind?.title ?? p.kind}>
      {kind && !error ? <kind.C data={data} id={p.id ?? ""} /> : <div className="viz-canvas error-box">Ismeretlen vagy hibás ábra: {p.kind} {error}</div>}
      <div className="viz-caption"><Blocks nodes={kids.filter((c) => c !== dataNode)} /></div>
    </section>
  );
}

export function VizHead({ title, source }: { title: string; source?: { kind: string; label: string } }) {
  return (
    <div className="viz-head">
      <h4>{title}</h4>
      {source && <span className={`source ${source.kind === "run" ? "run" : source.kind === "recorded" ? "recorded" : ""}`}>{source.label}</span>}
    </div>
  );
}
