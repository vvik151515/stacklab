import { render, screen, within } from "@testing-library/react";
import { expect, test } from "vitest";
import { Dashboard } from "../src/components/Dashboard";
import type { Knowledge, Library, LibraryChapter } from "../src/types";
import { Refused, server } from "./helpers";

const chapter = (id: string, number: number, hu: string, available = true): LibraryChapter =>
  ({ id, number, stage: "s1", station: null, hu, en: hu, target: "v0.1", prerequisites: [], available });
const library: Library = {
  packs: [{ id: "P", hu: "Python", en: "Python", private: false, chapters: [chapter("P1", 1, "Az első program"), chapter("P2", 2, "Feltételek"), chapter("P3", 3, "Ciklusok", false)] }],
  stages: [{ id: "s1", hu: "Alapok", en: "Basics", goal: "", outcomes: {}, project: null, chapters: ["P1", "P2", "P3"] }],
  route: [],
  threads: [],
  summary: { chapters: { P1: { items: 4, last: "" } }, last_position: null, projects: [] },
};
const row = { objectives: 5, sides: 10, measured: 0, mastered: 0, weak: [] };
const know: Knowledge = {
  chapters: [{ ...row, id: "P1", number: 1, hu: "Az első program", measured: 5, mastered: 3 }, { ...row, id: "P2", number: 2, hu: "Feltételek" }],
  sides: 20, measured: 5, mastered: 3, lasting: 0,
};
const next = { steps: [], situations: {} };

test("the bar of a chapter shows what the learner knows, and a chapter that is not ready has none", async () => {
  server({ "GET library": library, "GET next": next, "GET knowledge": know });
  render(<Dashboard />);
  const open = within(await screen.findByRole("region", { name: "Most olvasható" }));
  expect(await open.findByRole("img", { name: "3 elsajátítva, 2 folyamatban, összesen 10" })).toBeTruthy();
  expect(open.getByRole("img", { name: "0 elsajátítva, 0 folyamatban, összesen 10" })).toBeTruthy();
  const planned = screen.getByText("Ciklusok", { selector: ".unit-title" }).closest("li")!;
  expect(planned.querySelector(".know-bar")).toBeNull();
});

test("the chapters can be opened even when the learner's level cannot be worked out", async () => {
  server({ "GET library": library, "GET next": next, "GET knowledge": new Refused(500, "hiba") });
  render(<Dashboard />);
  expect((await screen.findAllByRole("link", { name: /Feltételek/ })).length).toBeGreaterThan(0);
  expect(screen.queryByText(/A sáv a saját haladásod/)).toBeNull();
});
