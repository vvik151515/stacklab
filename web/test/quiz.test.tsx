import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";
import { params } from "../src/chapter";
import { Quiz, readOptions, shuffled } from "../src/components/Quiz";
import { InChapter, node, type Recorded } from "./helpers";

const question = node((n) => params(n).id === "q1");

test("the options carry the mark and the explanation of the chapter's text", () => {
  const { options } = readOptions(question);
  expect(options.map((o) => o.right)).toEqual([false, true, false]);
  expect(options.every((o) => o.why.length > 0)).toBe(true);
});

test("shuffling keeps every option", () => {
  for (let n = 0; n < 8; n++) expect(shuffled(n).sort((a, b) => a - b)).toEqual(Array.from({ length: n }, (_, k) => k));
});

test("an answer is recorded by its place in the chapter, whatever order the options are shown in", async () => {
  vi.spyOn(Math, "random").mockReturnValue(0); // a fixed order that is not the original one
  const events: Recorded[] = [];
  render(<InChapter events={events}><Quiz n={question} /></InChapter>);
  expect(screen.getAllByRole("radio").map((r) => r.closest("label")?.textContent)).toEqual(["42", "76", "13"]);
  expect((screen.getByRole("button", { name: "Válasz beküldése" }) as HTMLButtonElement).disabled).toBe(true);
  await userEvent.click(screen.getByRole("radio", { name: "42" }));
  await userEvent.click(screen.getByRole("button", { name: "Biztos vagyok" }));
  await userEvent.click(screen.getByRole("button", { name: "Válasz beküldése" }));
  expect(events).toEqual([{ item: "q1", kind: "answer", payload: { choice: [1], correct: true, confidence: "biztos" } }]);
  expect(screen.getByText("✓ Jó válasz")).toBeTruthy();
});

test("after a wrong answer both explanations show, and there is another try", async () => {
  const events: Recorded[] = [];
  render(<InChapter events={events}><Quiz n={question} /></InChapter>);
  expect(screen.queryByText(/szorzást jelent/)).toBeNull();
  await userEvent.click(screen.getByRole("radio", { name: "13" }));
  await userEvent.click(screen.getByRole("button", { name: "Válasz beküldése" }));
  expect(events[0].payload).toEqual({ choice: [0], correct: false, confidence: null });
  expect(screen.getByText(/Ez az összegük/)).toBeTruthy();
  expect(screen.getByText(/szorzást jelent/)).toBeTruthy();
  expect(screen.queryByText(/nem egymás mellé/)).toBeNull(); // the option nobody chose stays quiet
  await userEvent.click(screen.getByRole("button", { name: "Újra" }));
  expect(screen.queryByText(/szorzást jelent/)).toBeNull();
});
