import { fireEvent, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test } from "vitest";
import { Tracer } from "../src/components/Tracer";
import type { TraceResult } from "../src/types";
import recorded from "./data/trace.json";
import program from "./data/program.py?raw";

const trace = recorded as unknown as TraceResult;
const position = () => screen.getByText(/^\d+ \/ \d+$/).textContent;
const variables = () => [...document.querySelectorAll(".vars tr")].map((r) => r.textContent);

test("a step shows the line that ran and what it changed", async () => {
  render(<Tracer code={program} trace={trace} />);
  expect(position()).toBe("1 / 10");
  expect(screen.getByText("1. sor lefutott.")).toBeTruthy();
  expect(variables()).toEqual(["foglaltint85"]);
  await userEvent.click(screen.getByRole("button", { name: "Következő lépés" }));
  await userEvent.click(screen.getByRole("button", { name: "Következő lépés" }));
  expect(screen.getByText(/A feltétel hamis/).textContent).toContain("Kimarad a 4. sor");
});

test("the arrow keys step both ways, and stop at the ends", () => {
  const { container } = render(<Tracer code={program} trace={trace} />);
  const press = (key: string) => fireEvent.keyDown(container.firstElementChild!, { key });
  press("ArrowLeft");
  expect(position()).toBe("1 / 10");
  press("ArrowRight");
  expect(position()).toBe("2 / 10");
  press("End");
  press("ArrowRight");
  expect(position()).toBe("10 / 10");
  expect(document.querySelector(".stdout-box")!.textContent).toBe("FIGYELEM\nC:\nD:\n");
});

test("the output grows with the steps", () => {
  render(<Tracer code={program} trace={trace} />);
  const slider = screen.getByRole("slider", { name: "Lépés" });
  const outputs = trace.views.map((_, k) => {
    fireEvent.change(slider, { target: { value: String(k) } });
    return document.querySelector(".stdout-box")!.textContent!;
  });
  outputs.slice(1).forEach((o, k) => { expect(o.startsWith(outputs[k])).toBe(true); });
});

test("a new recording starts from its first step", () => {
  const { container, rerender } = render(<Tracer code={program} trace={trace} />);
  fireEvent.keyDown(container.firstElementChild!, { key: "End" });
  rerender(<Tracer code={program} trace={{ ...trace }} />);
  expect(position()).toBe("1 / 10");
});

test("a program that does not start says why", () => {
  render(<Tracer code="print(" trace={{ ...trace, views: [], error: { type: "SyntaxError", message: "'(' was never closed", line: 1 } }} />);
  expect(screen.getByText(/el sem indult: SyntaxError/)).toBeTruthy();
});
