import { useState } from "react";
import { useChapter } from "../chapter";
import type { GivenFile, WrittenFile } from "../types";

/** The files that lie next to the program. The learner may rewrite them: a program that reads a file is tried out by
 *  changing the file, not the code (ADR 0035). */
export function useGiven(id: string) {
  const { index } = useChapter();
  return useFiles(index.files[id] ?? NONE);
}
const NONE: GivenFile[] = [];

export function useFiles(original: GivenFile[]) {
  const [files, setFiles] = useState(original);
  const changed = files.some((f, k) => f.text !== original[k].text);
  const box = files.length > 0 && <FilesBox files={files} original={original} onChange={setFiles} />;
  return { files, changed, box };
}

function FilesBox({ files, original, onChange }: { files: GivenFile[]; original: GivenFile[]; onChange: (f: GivenFile[]) => void }) {
  const [open, setOpen] = useState(0);
  const [editing, setEditing] = useState(false);
  const f = files[open];
  const lines = f.text.replace(/\n$/, "").split("\n");
  const change = (text: string) => onChange(files.map((x, k) => (k === open ? { ...x, text } : x)));
  return (
    <div className="files">
      <div className="files-head">
        <span className="small muted">A program mappájában:</span>
        {files.length === 1 ? <b className="file-name">{f.name}</b> : (
          <span className="seg" role="group" aria-label="Fájlok">
            {files.map((x, k) => <button key={x.name} aria-pressed={k === open} onClick={() => setOpen(k)}>{x.name}</button>)}
          </span>
        )}
        <span className="files-do">
          {f.text !== original[open].text && <button className="btn quiet small" onClick={() => change(original[open].text)}>Eredeti</button>}
          <button className="btn quiet small" aria-pressed={editing} onClick={() => setEditing(!editing)}>{editing ? "Kész" : "Átírom"}</button>
        </span>
      </div>
      {editing ? (
        <textarea className="stdin" aria-label={`${f.name} tartalma`} value={f.text} onChange={(e) => change(e.target.value)} spellCheck={false} wrap="off" rows={Math.min(14, Math.max(3, f.text.split("\n").length))} />
      ) : (
        <ol className="file-lines" tabIndex={0} aria-label={`${f.name} tartalma`}>{f.text === "" ? <li className="muted empty">(üres fájl)</li> : lines.map((l, k) => <li key={k}><span>{l}</span></li>)}</ol>
      )}
    </div>
  );
}

const STATE = { new: "új fájl", changed: "megváltozott", deleted: "törölve" };

/** What the program left in its folder. */
export function Written({ files }: { files: WrittenFile[] }) {
  return (
    <div className="written">
      <div className="small muted">{files.length === 1 ? "Ez változott a mappában" : "Ezek változtak a mappában"}</div>
      {files.map((f) => (
        <div key={f.name}>
          <div className="files-head"><b className="file-name">{f.name}</b><span className="tag">{STATE[f.state]}</span>{f.state !== "deleted" && <span className="small muted">{f.size} bájt{f.encoding ? ", nem UTF-8" : ""}</span>}</div>
          {f.state !== "deleted" && <pre>{f.text || "(üres)"}</pre>}
        </div>
      ))}
    </div>
  );
}
