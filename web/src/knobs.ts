// The values of an example that can be changed on the spot. Same rules as engine/stacklab/core/knobs.py,
// and tests/test_knobs.py runs both. No React here, so that Node can load the file.

/** One value: a number between two ends, or a text out of a list. */
export interface Knob { name: string; min?: string; max?: string; step?: string; options?: string[] }

export function knobsOf(vary: string | undefined): Knob[] {
  return (vary ?? "").split(",").map((s) => s.trim()).filter(Boolean).map((s) => {
    const [name, ...rest] = s.split(":");
    const whole = rest.join(":");
    return whole.includes("|") ? { name, options: whole.split("|") } : { name, min: rest[0], max: rest[1], step: rest[2] ?? "1" };
  });
}

/** What a slider gives, written the way the program had it: 85 stays 85.0 where the range has a decimal. */
export function numberText(k: Knob, value: string): string {
  const places = Math.max(...[k.min, k.max, k.step].map((x) => (x ?? "").split(".")[1]?.length ?? 0));
  return Number(value).toFixed(places);
}

/** False and True are values of their own, not texts. */
const isAnswer = (k: Knob) => k.options?.length === 2 && k.options.includes("False") && k.options.includes("True");

const lineOf = (name: string) => new RegExp(`^${name}[ \\t]*=[ \\t]*("(?:[^"\\\\\\n]|\\\\.)*"|True|False|-?[\\d_.]+)([ \\t]*(?:#[^\\n]*)?)$`, "m");

export function valueIn(code: string, name: string): string {
  const raw = lineOf(name).exec(code)?.[1] ?? "";
  return raw.startsWith('"') ? (JSON.parse(raw) as string) : raw.replaceAll("_", "");
}

export function withValue(code: string, k: Knob, value: string): string {
  const text = isAnswer(k) ? value : k.options ? JSON.stringify(value) : numberText(k, value);
  return code.replace(lineOf(k.name), (_all, _old, tail: string) => `${k.name} = ${text}${tail}`);
}
