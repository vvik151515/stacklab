/** Keyboard input for a run: what the program's input() calls read, one answer per line. */
export const usesInput = (code: string) => /\binput\s*\(/.test(code);

export function StdinBox({ value, onChange }: { value: string; onChange: (v: string) => void }) {
  return (
    <label className="stdin-box">
      <span className="small">
        Bemenet: amit a program az <code>input()</code> hívásoknak kap, soronként egy válasz. A beírt szöveg nem jelenik
        meg a kimenetben, csak a kérdések.
      </span>
      <textarea className="stdin" value={value} onChange={(e) => onChange(e.target.value)} spellCheck={false} rows={Math.max(2, value.split("\n").length)} />
    </label>
  );
}
