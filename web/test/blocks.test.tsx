import { render, screen, within } from "@testing-library/react";
import { expect, test } from "vitest";
import { Blocks } from "../src/components/Blocks";
import { chapter, InChapter } from "./helpers";

test("the page shows the tree that the engine made of a chapter", () => {
  render(<InChapter><Blocks nodes={chapter.body.children!} /></InChapter>);
  expect(screen.getByRole("heading", { level: 2, name: /Az első program/ }).id).toBe("az-elso-program");
  expect(screen.getByText("fontos").tagName).toBe("STRONG");
  expect(screen.getAllByRole("listitem").map((li) => li.textContent)).toContain("kettő");
  const table = screen.getByRole("table");
  expect(within(table).getAllByRole("columnheader").map((c) => c.textContent)).toEqual(["Név", "Érték"]);
  expect(within(table).getByText("85").style.textAlign).toBe("right");
});

test("a link to the web opens apart, a link to an example stays in the chapter", () => {
  render(<InChapter><Blocks nodes={chapter.body.children!} /></InChapter>);
  const web = screen.getByRole("link", { name: "külső oldal" });
  expect([web.getAttribute("target"), web.getAttribute("rel")]).toEqual(["_blank", "noreferrer"]);
  expect(screen.getByRole("link", { name: "másik példa" }).getAttribute("href")).toBe("#kod-ex1");
});

test("a tag written in the text never gets into the page", () => {
  const { container } = render(<InChapter><Blocks nodes={chapter.body.children!} /></InChapter>);
  expect(container.querySelector("script")).toBeNull();
  expect(container.textContent).toContain("A szöveg nem fut le.");
});
