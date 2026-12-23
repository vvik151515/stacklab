import type { ReactNode } from "react";

import type { Explanation, RunResult } from "../types";
import { Written } from "./Files";

export function ErrorExplanation({ e }: { e: Explanation }) {
  return (
    <Asked quiet={e.type === "Timeout"}>
      <b>{e.title}</b> <span className="muted small">({e.type})</span>
      <div>{e.meaning}</div>
      {e.causes.length > 0 && (
        <>
          <div className="small muted" style={{ marginTop: "0.4rem" }}>Gyakori okok</div>
          <ul>{e.causes.map((c) => <li key={c}>{c}</li>)}</ul>
        </>
      )}
      <div><span className="small muted">Mit nézz meg: </span>{e.check}</div>
    </Asked>
  );
}

/** The learner reads the message first; the explanation comes when asked for. A timeout has no message to read. */
function Asked({ quiet, children }: { quiet: boolean; children: ReactNode }) {
  if (quiet) return <div className="explain-err" role="note">{children}</div>;
  return (
    <div className="explain-err" role="note">
      <div>Olvasd el előbb magad, alulról felfelé: mi a baj, hányadik sorban, és melyik értékkel?</div>
      <details className="reveal">
        <summary>Segítség az üzenethez</summary>
        <div className="reveal-body">{children}</div>
      </details>
    </div>
  );
}

const norm = (s: string) => s.replace(/\r\n/g, "\n").replace(/\s+$/, "");

export function RunOutput({ result, expected, expectError }: { result: RunResult; expected?: string; expectError?: boolean }) {
  const failed = result.timed_out || result.exit_code !== 0;
  const matches = expected !== undefined && !failed && norm(result.stdout) === norm(expected);
  return (
    <div className="output" aria-live="polite">
      <div className="meta">
        {expected !== undefined && !expectError && (
          <span className={`verdict ${matches ? "ok" : "bad"}`}>{matches ? "✓ Egyezik a várt kimenettel" : "✗ Eltér a várt kimenettől"}</span>
        )}
        {expectError && <span className={`verdict ${failed ? "ok" : "bad"}`}>{failed ? "✓ Úgy állt le, ahogy vártuk" : "✗ Le kellett volna állnia, de lefutott"}</span>}
        <span>{result.timed_out ? "időtúllépés" : `kilépési kód ${result.exit_code}`}</span>
        <span>{result.seconds.toFixed(2)} s</span>
      </div>
      {expected !== undefined && !matches && !expectError ? (
        <div className="compare">
          <div>
            <div className="small muted">Kimenet</div>
            <pre>{result.stdout || "(üres)"}</pre>
          </div>
          <div>
            <div className="small muted">Várt kimenet</div>
            <pre>{expected}</pre>
          </div>
        </div>
      ) : (
        result.stdout && <pre>{result.stdout}</pre>
      )}
      {Boolean(result.written?.length) && <Written files={result.written!} />}
      {result.stderr && <pre style={{ color: "var(--red)" }}>{result.stderr}</pre>}
      {result.explanation && <ErrorExplanation e={result.explanation} />}
    </div>
  );
}
