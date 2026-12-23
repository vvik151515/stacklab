// A small Python highlighter for read-only code: keywords, strings, numbers, comments, calls.
import { type Mark, skipNote, verdictOf } from "./labels";

const KW = new Set(
  "False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case".split(" "),
);
const TOKEN = /(#[^\n]*)|("""[\s\S]*?"""|'''[\s\S]*?'''|[rbfu]{0,2}"(?:\\.|[^"\\\n])*"|[rbfu]{0,2}'(?:\\.|[^'\\\n])*')|(\b\d[\d_]*(?:\.\d+)?(?:e[+-]?\d+)?\b)|([A-Za-z_][A-Za-z0-9_]*)(?=\s*\()|([A-Za-z_][A-Za-z0-9_]*)/gi;

export function highlightLine(line: string, python: boolean): React.ReactNode[] {
  if (!python) return [line];
  const out: React.ReactNode[] = [];
  let last = 0;
  let k = 0;
  for (const m of line.matchAll(TOKEN)) {
    const at = m.index ?? 0;
    if (at > last) out.push(line.slice(last, at));
    const [text, com, str, num, call, word] = m;
    let cls = "";
    if (com) cls = "tok-com";
    else if (str) cls = "tok-str";
    else if (num) cls = "tok-num";
    else if (call) cls = KW.has(call) ? "tok-kw" : "tok-fn";
    else if (word && KW.has(word)) cls = "tok-kw";
    out.push(cls ? <span key={k++} className={cls}>{text}</span> : text);
    last = at + text.length;
  }
  if (last < line.length) out.push(line.slice(last));
  return out;
}

export function CodeLines({ code, lang = "python", current, errLine, hot, marks }: { code: string; lang?: string; current?: number; errLine?: number | null; hot?: Set<number>; marks?: Map<number, Mark> }) {
  const lines = code.replace(/\n$/, "").split("\n");
  return (
    <pre className="code" tabIndex={0}>
      <code>
        {lines.map((l, i) => (
          <span
            key={i}
            className={["ln", current === i + 1 ? "current" : "", errLine === i + 1 ? "errline" : "", hot?.has(i + 1) ? "current" : "", l.trim() && marks?.has(i + 1) ? marks.get(i + 1)!.state : ""].join(" ").trim()}
            title={skipNote(marks?.get(i + 1), l)}
          >
            <span className="src">{highlightLine(l, lang === "python")}</span>
            {verdictOf(marks?.get(i + 1), l) && <span className={`verdict-tag ${marks!.get(i + 1)!.state === "skip" ? "unasked" : String(marks!.get(i + 1)!.test)}`}>{verdictOf(marks?.get(i + 1), l)}</span>}
            {"\n"}
          </span>
        ))}
      </code>
    </pre>
  );
}
