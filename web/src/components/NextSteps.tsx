import { useEffect, useState } from "react";
import { api } from "../api";
import { linkProps } from "../router";
import type { Coaching } from "../types";

/** The next steps for this learner, each with its reason. */
export function NextSteps({ skipChapter }: { skipChapter?: string }) {
  const [data, setData] = useState<Coaching | null>(null);
  useEffect(() => { api.next().then(setData).catch(() => setData(null)); }, []);
  // the yellow card above already leads to the chapter in progress
  const steps = data?.steps.filter((s) => !(s.kind === "chapter" && s.chapter === skipChapter)) ?? [];
  if (steps.length === 0) return null;
  return (
    <section className="pack" aria-labelledby="next">
      <h2 id="next">Ezt ajánljuk most</h2>
      <ol className="next-steps">
        {steps.map((s) => (
          <li key={s.link + s.title}>
            <a {...linkProps(s.link)}>{s.kind === "repeat" ? `Nézd át újra: ${s.title}` : s.title}</a>
            <span className="small muted">{s.reason}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
