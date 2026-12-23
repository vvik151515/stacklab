import { Component, lazy, Suspense, type ComponentType, type ReactNode } from "react";

const Loading = () => <div className="loading">Betöltés…</div>;

/** A part of the program that is fetched when it is first shown. Until then `Waiting` stands in its place. */
export function later<P extends object>(load: () => Promise<ComponentType<P>>, Waiting: ComponentType<P> = Loading) {
  const Part = lazy(() => load().then((C) => ({ default: C }))) as unknown as ComponentType<P>;
  return function Later(props: P) {
    return <Suspense fallback={<Waiting {...props} />}><Part {...props} /></Suspense>;
  };
}

/** An error in a page stays in that page: the navigation around it goes on working. */
export class Boundary extends Component<{ children: ReactNode }, { error: string }> {
  state = { error: "" };
  static getDerivedStateFromError(e: unknown) {
    return { error: e instanceof Error ? e.message : String(e) };
  }
  render() {
    if (!this.state.error) return this.props.children;
    return (
      <div className="error-box" role="alert">
        <p>Ez az oldal most nem jelent meg: {this.state.error}</p>
        <button className="btn" onClick={() => location.reload()}>Újratöltés</button>
      </div>
    );
  }
}

const KEY = "stacklab.reloaded";

/** After an update, a page left open asks for files that are gone. Loading the new page helps, once. */
export function reloadAfterUpdate() {
  window.addEventListener("vite:preloadError", (e) => {
    if (Date.now() - Number(sessionStorage.getItem(KEY) ?? 0) < 10_000) return;
    sessionStorage.setItem(KEY, String(Date.now()));
    e.preventDefault();
    location.reload();
  });
}
