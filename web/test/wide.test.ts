import { beforeEach, expect, test } from "vitest";
import css from "../src/styles/lab.css?raw";

// There is no layout here, so these tests ask the style sheet for the rules that decide it.

beforeEach(() => {
  document.head.innerHTML = `<style>${css}</style>`;
  document.body.innerHTML = '<div class="task wide"><div class="task-body"></div><div class="plan"></div><div class="cell"></div></div>';
});

test("nothing in the large view of a task is wider than its place", () => {
  const parts = [...document.querySelectorAll(".task > *")].map((part) => getComputedStyle(part));
  expect(parts.map((p) => p.marginLeft)).toContain("17.6px");
  expect(parts.filter((p) => /[1-9]/.test(p.marginLeft) && p.width !== "auto")).toEqual([]);
});

test("the large view of a task scrolls instead of cutting off the result of a check", () => {
  const task = getComputedStyle(document.querySelector(".task")!);
  expect(getComputedStyle(document.querySelector(".cell")!).overflow).toBe("hidden");
  expect(task.overflow).toBe("auto");
  expect(task.getPropertyValue("grid-auto-rows")).toBe("max-content");
});
