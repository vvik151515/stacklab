import { fireEvent, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useState } from "react";
import { expect, test, vi } from "vitest";
import { type Command, Palette } from "../src/components/Palette";
import { server } from "./helpers";

const run = vi.fn();
const commands: Command[] = [{ id: "a", group: "Oldal", label: "Áttekintés", run }, { id: "b", group: "Kérdés", label: "5. kérdés: Mi?", run: () => {} }];
const hit = (title: string) => ({ title, chapter: "P5", number: 5, chapter_hu: "Elágazás", anchor: "az-if", section: "Az if", kind: "text", snippet: "az \u0002if\u0003 sora" });

function Page() {
  const [open, setOpen] = useState(false);
  return <><button>gomb</button><Palette open={open} setOpen={setOpen} commands={commands} /></>;
}
const open = () => fireEvent.keyDown(window, { key: "k", ctrlKey: true });

test("Ctrl+K opens it, Esc closes it and gives the focus back", () => {
  render(<Page />);
  screen.getByText("gomb").focus();
  open();
  expect(document.activeElement).toBe(screen.getByRole("combobox"));
  fireEvent.keyDown(window, { key: "Escape" });
  expect(screen.queryByRole("dialog")).toBeNull();
  expect(document.activeElement).toBe(screen.getByText("gomb"));
});

test("a page is found without its accents", async () => {
  server({ "GET search?q=attek": { hits: [], loose: false } });
  render(<Page />);
  open();
  await userEvent.type(screen.getByRole("combobox"), "attek{Enter}");
  expect(run).toHaveBeenCalledOnce();
});

test("Enter goes to the place that was found", async () => {
  server({ "GET search?q=if": { hits: [hit("Az if")], loose: false } });
  render(<Page />);
  open();
  await userEvent.type(screen.getByRole("combobox"), "if");
  expect((await screen.findByText("if", { selector: "mark" })).closest("li")!.textContent).toContain("5. fejezet");
  await userEvent.keyboard("{Enter}");
  expect(location.pathname + location.hash).toBe("/olvaso/P5#az-if");
});

test("a late answer to an earlier question is thrown away", async () => {
  let late: (v: unknown) => void = () => {};
  server({ "GET search?q=if": () => new Promise((r) => { late = r; }), "GET search?q=ifa": { hits: [hit("új")], loose: false } });
  render(<Page />);
  open();
  const field = screen.getByRole("combobox");
  await userEvent.type(field, "if");
  await new Promise((r) => setTimeout(r, 160)); // the question has gone out
  await userEvent.type(field, "a");
  await screen.findByText("if", { selector: "mark" });
  late({ hits: [], loose: false });
  await new Promise((r) => setTimeout(r, 20));
  expect(screen.getAllByRole("option")).toHaveLength(1);
});
