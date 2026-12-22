import { useEffect, useState } from "react";

// A small History API router: the server returns the page for every non-API path.
export function navigate(to: string) {
  // the same address again still counts: it scrolls back to its anchor
  if (to !== location.pathname + location.hash) history.pushState(null, "", to);
  window.dispatchEvent(new PopStateEvent("popstate"));
}

export function usePath(): string {
  const [path, setPath] = useState(location.pathname);
  useEffect(() => {
    const on = () => setPath(location.pathname);
    window.addEventListener("popstate", on);
    return () => window.removeEventListener("popstate", on);
  }, []);
  return path;
}

export function linkProps(to: string) {
  return {
    href: to,
    onClick: (e: React.MouseEvent) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      navigate(to);
      window.scrollTo(0, 0);
    },
  };
}
