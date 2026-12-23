import { useEffect, useState } from "react";

/** A cell or a task over the whole window: long code and the step view need more room than a column of text. */
export function useWide(): [boolean, (wide: boolean) => void] {
  const [wide, setWide] = useState(false);
  useEffect(() => {
    if (!wide) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape" || e.defaultPrevented) return; // the editor closes its own list first
      e.stopPropagation(); // Esc leaves this view, not the focus mode under it
      setWide(false);
    };
    window.addEventListener("keydown", onKey, true);
    document.documentElement.classList.add("has-wide");
    return () => { window.removeEventListener("keydown", onKey, true); document.documentElement.classList.remove("has-wide"); };
  }, [wide]);
  return [wide, setWide];
}

export function WideButton({ wide, onToggle }: { wide: boolean; onToggle: (wide: boolean) => void }) {
  return <button className="btn quiet small" onClick={() => onToggle(!wide)} title={wide ? "Esc" : "A teljes ablakot kitölti"}>{wide ? "Vissza az oldalra" : "Nagy nézet"}</button>;
}
