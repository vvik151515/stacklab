import { useEffect, useState } from "react";

export type Theme = "light" | "dark";
export type Size = "s" | "m" | "l";

function initialTheme(): Theme {
  const asked = new URLSearchParams(location.search).get("tema");
  if (asked === "vilagos") return "light";
  if (asked === "sotet") return "dark";
  const saved = localStorage.getItem("tanoda.theme");
  if (saved === "light" || saved === "dark") return saved;
  return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

export function usePrefs() {
  const [theme, setTheme] = useState<Theme>(initialTheme);
  const [size, setSize] = useState<Size>(() => (localStorage.getItem("tanoda.size") as Size) || "m");
  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("tanoda.theme", theme);
  }, [theme]);
  useEffect(() => {
    document.documentElement.dataset.size = size;
    localStorage.setItem("tanoda.size", size);
  }, [size]);
  return { theme, setTheme, size, setSize };
}
