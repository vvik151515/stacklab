import { expect, test, vi } from "vitest";
import { reloadAfterUpdate } from "../src/later";
import { locate } from "../src/quote";
import { ago } from "../src/profile";
import { navigate } from "../src/router";
import { slug } from "../src/chapter";

function page(html: string): Element {
  document.body.innerHTML = `<div>${html}</div>`;
  return document.body.firstElementChild!;
}

test("a quote is found across tags and line breaks, and the second one is the second one", () => {
  const root = page("<p>Az <b>if</b> dönt.\n Az if   dönt.</p><p class='notes'>Az if dönt.</p>");
  const first = locate(root, "Az if dönt.")!;
  expect(first.toString()).toBe("Az if dönt.");
  const second = locate(root, "Az if dönt.", 1)!;
  expect(second.toString().replace(/\s+/g, " ")).toBe("Az if dönt.");
  expect(second.compareBoundaryPoints(Range.START_TO_START, first)).toBe(1);
  expect(locate(root, "Az if dönt.", 2)).toBeNull(); // the learner's own notes are not the text
  expect(locate(root, "nincs benne")).toBeNull();
});

test("an address of a section has no accents and no signs", () => {
  expect(slug("Mit ír ki? – Őrült űrhajó")).toBe("mit-ir-ki-orult-urhajo");
});

test("the days since the last visit are counted by the calendar", () => {
  vi.useFakeTimers({ now: new Date(2026, 2, 10, 0, 30) });
  expect(ago(new Date(2026, 2, 10, 0, 5).toISOString())).toBe("ma");
  expect(ago(new Date(2026, 2, 9, 23, 55).toISOString())).toBe("tegnap");
  expect(ago(new Date(2026, 2, 1, 12).toISOString())).toBe("9 napja");
});

test("going to the page that is open does not fill the history", () => {
  const before = history.length;
  navigate("/hibaim");
  navigate("/hibaim");
  expect(history.length).toBe(before + 1);
});

test("a page left open over an update loads again, but only once", () => {
  const reload = vi.fn();
  vi.stubGlobal("location", { ...location, reload });
  reloadAfterUpdate();
  const lost = () => window.dispatchEvent(new Event("vite:preloadError", { cancelable: true }));
  expect(lost()).toBe(false);
  expect(lost()).toBe(true); // the second time the error is shown
  expect(reload).toHaveBeenCalledOnce();
});
