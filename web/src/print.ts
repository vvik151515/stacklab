import { useEffect } from "react";

/** Prepares the page for the browser's own printing, which can also save it as a PDF, and puts everything back after it. */
export function usePrint(title: string) {
  useEffect(() => {
    let undo: (() => void)[] = [];
    const before = () => {
      const root = document.documentElement;
      const { theme } = root.dataset;
      const name = document.title;
      root.dataset.theme = "light";
      document.title = title; // the browser offers it as the file name
      undo = [() => { root.dataset.theme = theme; document.title = name; }];
      // a closed explanation would be missing from the paper; the hints and the solutions stay out anyway
      for (const d of document.querySelectorAll<HTMLDetailsElement>(".cell details:not([open])")) {
        d.open = true;
        undo.push(() => { d.open = false; });
      }
    };
    const after = () => { for (const f of undo) f(); undo = []; };
    window.addEventListener("beforeprint", before);
    window.addEventListener("afterprint", after);
    return () => { after(); window.removeEventListener("beforeprint", before); window.removeEventListener("afterprint", after); };
  }, [title]);
}

/** Pictures below the screen are not loaded yet; without this they would be empty on the paper. */
export async function printChapter() {
  const pictures = [...document.querySelectorAll<HTMLImageElement>(".article img")];
  pictures.forEach((i) => { i.loading = "eager"; });
  await Promise.all(pictures.map((i) => i.decode().catch(() => undefined)));
  window.print();
}
