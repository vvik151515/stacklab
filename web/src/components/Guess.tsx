import { compare, errorName, sameError } from "../predict";
import type { RunResult } from "../types";

/** Asks what the learner expects before an example runs. It is practice: the measured predictions are in the text (ADR 0026). */
export function Guess({ id, value, onChange, error, edited }: { id: string; value: string; onChange: (v: string) => void; error: boolean; edited: boolean }) {
  const field = `sejtes-${id}`;
  return (
    <div className="guess">
      <label htmlFor={field}>
        {error ? "Ez a program hibával áll le. Mi a hiba neve?" : edited ? "Átírtad a programot. Mit ír ki most?" : "Mit ír ki a program?"}
      </label>
      {error ? (
        <input id={field} type="text" value={value} onChange={(e) => onChange(e.target.value)} spellCheck={false} autoComplete="off" autoFocus />
      ) : (
        <textarea id={field} value={value} onChange={(e) => onChange(e.target.value)} spellCheck={false} autoFocus />
      )}
      <p className="small muted">
        {error ? "Az angol nevét írd be, ahogyan a hibaüzenet utolsó sora kezdődik." : "Soronként írd, ahogyan a képernyőn látnád."} A tudásszintedbe nem számít bele.
      </p>
    </div>
  );
}

const show = (s: string | null, none: string) => (s === null ? <span className="muted">{none}</span> : <pre>{s === "" ? "(üres sor)" : s}</pre>);

export function GuessResult({ guess, run, error, onTrace }: { guess: string; run: RunResult; error: boolean; onTrace: () => void }) {
  const name = errorName(run.stderr);
  const stopped = run.timed_out || run.exit_code !== 0;
  if (error) {
    const right = sameError(guess, name);
    return (
      <div className="output guess-result" aria-live="polite">
        <span className={`verdict ${right ? "ok" : "bad"}`}>{right ? `✓ Eltaláltad: ${name}` : `✗ Te ezt vártad: ${guess.trim()}, a hiba neve: ${name || "nem volt hiba"}`}</span>
      </div>
    );
  }
  if (stopped)
    return (
      <div className="output guess-result" aria-live="polite">
        <span className="verdict bad">✗ {run.timed_out ? "A program nem ért véget időben" : `A program hibával állt le: ${name}`}</span>
        <p>Kimenetet vártál. Olvasd el a hibaüzenetet, és keresd meg, melyik sor okozza.</p>
      </div>
    );
  const r = compare(guess, run.stdout);
  return (
    <div className="output guess-result" aria-live="polite">
      <span className={`verdict ${r.right ? "ok" : "bad"}`}>{r.right ? "✓ Pontosan ezt vártad" : r.spaces ? `Majdnem: a ${r.line}. sorban csak a szóközök térnek el` : `✗ Az első eltérés a ${r.line}. sorban van`}</span>
      {!r.right && (
        <>
          <div className="compare">
            <div><div className="small muted">Te ezt vártad</div>{show(r.guessed, "itt már nem vártál sort")}</div>
            <div><div className="small muted">A program ezt írta</div>{show(r.printed, "itt már nem írt ki semmit")}</div>
          </div>
          <p>Mielőtt továbbmész, keresd meg, miért. <button className="btn quiet small" onClick={onTrace}>Végignézem lépésenként</button></p>
        </>
      )}
    </div>
  );
}
