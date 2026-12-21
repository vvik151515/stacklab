import { useEffect, useRef, useState } from "react";
import { api } from "../api";

/** Calls a server-side generator whenever the input changes (debounced), keeping the last good result. */
export function useViz<T>(kind: string, body: unknown, delay = 60): { data: T | null; error: string } {
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState("");
  const key = JSON.stringify(body);
  const seq = useRef(0);
  useEffect(() => {
    const n = ++seq.current;
    const t = window.setTimeout(() => {
      api
        .viz<T>(kind, JSON.parse(key))
        .then((d) => n === seq.current && (setData(d), setError("")))
        .catch((e) => n === seq.current && setError(String(e.message ?? e)));
    }, delay);
    return () => window.clearTimeout(t);
  }, [kind, key, delay]);
  return { data, error };
}
