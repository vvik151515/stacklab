/** What one place shows at one moment, as the server computed it (engine/stacklab/viz/clocks.py). */
export interface Shown { time: string; date: string; day: string; offset: number; text: string; again: boolean; wall: number }

export type Met = "again" | "dates" | "closer" | "differs";

/** The goals of the figure that hold at step `at`, when the time is measured from step `mark`. */
export function met(frames: Shown[][], every: number, at: number, mark: number): Met[] {
  const [here, there] = [frames[at][0], frames[at][1]];
  const found: Met[] = [];
  if (here.again) found.push("again");
  if (frames[at].some((p) => p.date !== here.date)) found.push("dates");
  if (there && Math.abs(here.offset - there.offset) === 300) found.push("closer");
  if (here.wall - frames[mark][0].wall !== (at - mark) * every) found.push("differs");
  return found;
}

/** 90 is "1 óra 30 perc", -60 is "−1 óra". */
export function lasting(minutes: number): string {
  const [h, m] = [Math.floor(Math.abs(minutes) / 60), Math.abs(minutes) % 60];
  const parts = [h ? `${h} óra` : "", m || !h ? `${m} perc` : ""].filter(Boolean).join(" ");
  return (minutes < 0 ? "−" : "") + parts;
}

/** 330 is "+05:30". */
export function offsetText(minutes: number): string {
  const two = (n: number) => String(n).padStart(2, "0");
  return `${minutes < 0 ? "−" : "+"}${two(Math.floor(Math.abs(minutes) / 60))}:${two(Math.abs(minutes) % 60)}`;
}
