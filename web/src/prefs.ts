import { useEffect, useState } from "react";

export type Theme = "light" | "dark";
export type Size = "s" | "m" | "l";

/** A setting saved in this browser; "tanoda." is the key prefix from before the rename. */
function stored(key: string): string | null {
  return localStorage.getItem(`stacklab.${key}`) ?? localStorage.getItem(`tanoda.${key}`);
}

function initialTheme(): Theme {
  const asked = new URLSearchParams(location.search).get("tema");
  if (asked === "vilagos") return "light";
  if (asked === "sotet") return "dark";
  const saved = stored("theme");
  if (saved === "light" || saved === "dark") return saved;
  return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

export function usePrefs() {
  const [theme, setTheme] = useState<Theme>(initialTheme);
  const [size, setSize] = useState<Size>(() => (stored("size") as Size) || "m");
  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("stacklab.theme", theme);
  }, [theme]);
  useEffect(() => {
    document.documentElement.dataset.size = size;
    localStorage.setItem("stacklab.size", size);
  }, [size]);
  const [focus, setFocus] = useState(() => stored("focus") === "on");
  useEffect(() => localStorage.setItem("stacklab.focus", focus ? "on" : "off"), [focus]);
  return { theme, setTheme, size, setSize, focus, setFocus };
}

/** Whether the overview shows only the chapters of the shorter route. */
export function useShortRoute(): [boolean, (on: boolean) => void] {
  const [short, setShort] = useState(() => stored("route") === "short");
  useEffect(() => localStorage.setItem("stacklab.route", short ? "short" : "full"), [short]);
  return [short, setShort];
}
