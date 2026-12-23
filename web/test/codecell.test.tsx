import { act, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { expect, test, vi } from "vitest";
import { params } from "../src/chapter";
import { CodeCell } from "../src/components/CodeCell";
import { InChapter, node, type Recorded, server } from "./helpers";

const example = node((n) => n.type === "code" && params(n).id === "ex1");
const ran = { exit_code: 0, timed_out: false, stdout: "42\n", stderr: "", seconds: 0.01, written: {}, explanation: null };

test("an example runs on the server, and the run is recorded", async () => {
  const asked = server({ "POST run": ran });
  const events: Recorded[] = [];
  render(<InChapter events={events}><CodeCell node={example} /></InChapter>);
  await userEvent.click(screen.getByRole("button", { name: "Futtatás" }));
  expect(await screen.findByText("✓ Egyezik a várt kimenettel")).toBeTruthy();
  expect(asked[0].body).toMatchObject({ code: example.text, chapter: "X1", stdin: "" });
  expect(events).toEqual([{ item: "ex1", kind: "run", payload: { exit_code: 0, edited: false } }]);
});

test("the prediction is asked for before the output is shown", async () => {
  server({ "POST run": ran });
  const events: Recorded[] = [];
  render(<InChapter events={events}><CodeCell node={example} /></InChapter>);
  await userEvent.click(screen.getByRole("button", { name: "Előbb megjósolom" }));
  const go = screen.getByRole("button", { name: "Futtatás és összevetés" }) as HTMLButtonElement;
  expect(go.disabled).toBe(true);
  await userEvent.type(screen.getByRole("textbox"), "13");
  await userEvent.click(go);
  expect(await screen.findByText(/Az első eltérés az 1\. sorban van/)).toBeTruthy();
  expect(events[0].payload).toMatchObject({ guess: "13" });
});

test("a saved version comes back in the editor, and the original is one click away", async () => {
  const asked = server({ "PUT code": { status: "ok" } });
  const { container } = render(<InChapter progress={{ code: { ex1: "print(7 * 8)" } }}><CodeCell node={example} /></InChapter>);
  expect(container.querySelector(".waiting pre")?.textContent).toContain("print(7 * 8)"); // until the editor is here
  await vi.waitFor(() => expect(container.querySelector(".cm-content")?.textContent).toBe("print(7 * 8)"));
  expect(screen.getByText("módosítva")).toBeTruthy();
  await act(async () => screen.getByRole("button", { name: "Eredeti" }).click());
  expect(asked.at(-1)).toMatchObject({ method: "PUT", path: "code", body: { chapter: "X1", item: "ex1", source: example.text } });
  expect(container.querySelector(".cm-content")?.textContent).toBe("print(7 * 6)");
});
