import { later } from "../later";
import type { EditorProps } from "./CodeMirror";

/** The code editor. It is more than half of the program's code, so it arrives when a page first needs it. */
export const Editor = later(() => import("./CodeMirror").then((m) => m.CodeMirror), Waiting);

/** The same text in the same place, so that nothing jumps when the editor takes over. */
function Waiting({ value, label, minLines = 4 }: EditorProps) {
  return (
    <div className="editor waiting" style={{ minHeight: `${minLines * 1.6}em` }}>
      <pre><span className="sr-only">{label}: </span>{value}</pre>
    </div>
  );
}
