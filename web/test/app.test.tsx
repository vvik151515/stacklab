import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, expect, test, vi } from "vitest";
import { App } from "../src/App";
import { Boundary } from "../src/later";
import { navigate } from "../src/router";
import type { Library } from "../src/types";
import { Refused, server } from "./helpers";

const anna = { id: "p1", name: "Anna", created: "2026-01-05T10:00:00Z", last_used: null, last_position: null, last_chapter: null };
const bela = { ...anna, id: "p2", name: "Béla" };
const everyone = { profiles: [anna, bela], deleted: [], first_chapter: "P1" };
const library: Library = { packs: [], stages: [], route: [], threads: [], summary: { chapters: {}, last_position: null, projects: [] } };
const answers = { "GET profiles": everyone, "GET library": library, "GET next": { steps: [], situations: {} }, "GET knowledge": { chapters: [], sides: 0, measured: 0, mastered: 0, lasting: 0 }, "POST profiles/p1/open": anna };

beforeEach(() => vi.spyOn(console, "error").mockImplementation(() => {})); // React repeats every caught error there

const Broken = () => { throw new Error("elromlott"); };

test("nobody gets in without choosing a learner, and every request names the chosen one", async () => {
  const asked = server(answers);
  render(<App />);
  await userEvent.click(await screen.findByRole("button", { name: /Anna/ }));
  expect(await screen.findByRole("navigation", { name: "Fő navigáció" })).toBeTruthy();
  await vi.waitFor(() => expect(asked.some((a) => a.path === "next")).toBe(true));
  expect(asked.find((a) => a.path === "profiles")!.headers["X-StackLab-Profile"]).toBe("");
  expect(asked.filter((a) => a.path === "next").every((a) => a.headers["X-StackLab-Profile"] === "p1")).toBe(true);
});

test("the choice is remembered until the program starts again", async () => {
  server(answers);
  localStorage.setItem("stacklab.profile", JSON.stringify({ id: "p1", session: "" }));
  const { unmount } = render(<App />);
  expect(await screen.findByRole("navigation", { name: "Fő navigáció" })).toBeTruthy();
  unmount();
  localStorage.setItem("stacklab.profile", JSON.stringify({ id: "p1", session: "of an earlier start" }));
  render(<App />);
  expect(await screen.findByText("Ki tanul most?")).toBeTruthy();
});

test("when the server no longer knows the learner, the choice comes back", async () => {
  localStorage.setItem("stacklab.profile", JSON.stringify({ id: "p1", session: "" }));
  server({ ...answers, "GET next": new Refused(428, "válassz profilt") });
  render(<App />);
  expect(await screen.findByText("Ki tanul most?")).toBeTruthy();
});

test("a page is fetched when it is opened", async () => {
  localStorage.setItem("stacklab.profile", JSON.stringify({ id: "p1", session: "" }));
  server({ ...answers, "GET mistakes": { rows: [], open: 0 } });
  render(<App />);
  await screen.findByRole("navigation", { name: "Fő navigáció" });
  navigate("/hibaim");
  expect(await screen.findByText("Betöltés…")).toBeTruthy();
  expect(await screen.findByRole("heading", { level: 1 })).toBeTruthy();
});

test("an error in a page stays in that page", () => {
  render(<><nav>menü</nav><Boundary><Broken /></Boundary></>);
  expect(screen.getByText("menü")).toBeTruthy();
  expect(screen.getByRole("alert").textContent).toContain("elromlott");
});
