import { useId, useLayoutEffect, useRef, useState } from "react";
import { article, FRAME, KIND } from "../labels";
import { arrow, columnsOf, namesOf, pointsTo, upright, type Box } from "../memory";
import type { MemoryCell, MemoryPicture } from "../types";

/** Names on the left, objects on the right, an arrow for "stands for". Two arrows to one box: one object with two names. */
export function Memory({ picture }: { picture?: MemoryPicture }) {
  const box = useRef<HTMLDivElement>(null);
  const head = useId();
  const [arrows, setArrows] = useState<{ d: string; shared: boolean }[]>([]);
  const names = picture ? namesOf(picture) : [];

  useLayoutEffect(() => {
    const root = box.current;
    if (!root || !picture) return setArrows([]);
    const measure = () => {
      const zero = root.getBoundingClientRect();
      const at = (e: Element): Box => {
        const b = e.getBoundingClientRect();
        return { left: b.left - zero.left, right: b.right - zero.left, top: b.top - zero.top, bottom: b.bottom - zero.top };
      };
      setArrows([...root.querySelectorAll<HTMLElement>("[data-to]")].flatMap((e) => {
        const target = root.querySelector(`[data-object="${e.dataset.to}"]`);
        const column = e.closest(".mem-objects, .mem-frames");
        return target && column ? [{ d: arrow(at(e), at(target), at(column).right), shared: namesOf(picture)[Number(e.dataset.to)].length > 1 }] : [];
      }));
    };
    measure();
    const watch = new ResizeObserver(measure);
    watch.observe(root);
    return () => watch.disconnect();
  }, [picture]);

  const value = (c: MemoryCell) => {
    const to = pointsTo(c);
    if (to === null) return <span className="mem-value">{"text" in c ? c.text : ""}</span>;
    return <span className="mem-dot" data-to={to}><span className="sr-only">{article(to + 1)} {to + 1}. dobozra mutat</span></span>;
  };

  const drawn = (k: number) => {
    const o = picture!.objects[k];
    return (
      <div key={k} className={`mem-object ${names[k].length > 1 ? "shared" : ""}`} data-object={k}>
        <h4><span className="sr-only">{k + 1}. doboz: </span>{o.type === o.kind ? KIND[o.kind] : o.type}{o.size === 0 ? ", üres" : ""}</h4>
        {o.cells.length > 0 && (
          <div className={`mem-cells ${o.kind} ${upright(o) ? "upright" : ""}`}>
            {o.cells.map(([key, c], j) => <div key={j} className="mem-cell">{key !== null && <span className="mem-key">{key}</span>}{value(c)}</div>)}
            {o.size > o.cells.length && <div className="mem-cell more">és még {o.size - o.cells.length}</div>}
          </div>
        )}
        {names[k].length > 1 && <p className="mem-shared">{names[k].length} név, egyetlen {KIND[o.kind]}: {names[k].join(", ")}</p>}
      </div>
    );
  };

  if (!picture) return <div className="memory"><p className="small muted">Itt még nincs lista, szótár vagy halmaz a memóriában.</p></div>;
  return (
    <div className="memory" role="group" aria-label="Memória" tabIndex={0}>
      <div className="mem-board" ref={box}>
        <div className="mem-frames">
          {picture.frames.map((f, k) => (
            <div key={k} className="mem-frame">
              <h4>{f.name === "<modul>" ? "A főprogram nevei" : FRAME[f.name] ?? `${f.name} nevei`}</h4>
              {f.names.length === 0 && <p className="small muted">még nincs</p>}
              {f.names.map(([name, c]) => <div key={name} className="mem-name"><code>{name}</code>{value(c)}</div>)}
            </div>
          ))}
        </div>
        {columnsOf(picture).map((column, n) => (
          <div key={n} className="mem-objects">
            {column.map(drawn)}
            {n === 0 && picture.left_out && <p className="small muted">A többi már nem fért ki.</p>}
          </div>
        ))}
        <svg className="mem-arrows" aria-hidden="true">
          <defs>
            {["", "shared"].map((c) => (
              <marker key={c} id={head + c} viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path className={c} d="M0 0 L8 4 L0 8 z" /></marker>
            ))}
          </defs>
          {arrows.map((a, k) => <path key={k} d={a.d} className={a.shared ? "shared" : ""} markerEnd={`url(#${head}${a.shared ? "shared" : ""})`} />)}
        </svg>
      </div>
    </div>
  );
}
