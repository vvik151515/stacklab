import { fireEvent, render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { JsonScan } from "../src/viz/JsonScan";
import { server } from "./helpers";

test("the characters of the JSON figure can be reached with the arrow keys", async () => {
  const char = (i: number, ch: string, role: string) => ({ i, ch, role, typographic: null });
  server({ "POST viz/jsonscan": { chars: [char(0, '"', "open"), char(1, "a", "inside"), char(2, '"', "close")], verdict: { ok: true }, source: { kind: "run", label: "futtatva" } } });
  render(<JsonScan id="x" data={{ text: '"a"' }} />);
  const line = await screen.findByRole("slider", { name: "Karakter" });
  for (const key of ["ArrowRight", "ArrowRight", "ArrowRight", "ArrowRight"]) fireEvent.keyDown(line, { key });
  expect(line.getAttribute("aria-valuenow")).toBe("2");
  fireEvent.keyDown(line, { key: "ArrowLeft" });
  expect(line.getAttribute("aria-valuetext")).toMatch(/^a: /);
});
