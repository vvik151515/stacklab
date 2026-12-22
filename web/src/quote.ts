// Finds a quoted piece of text in a section, and the quote a selection stands for.
// Text is compared without whitespace: line breaks and indentation differ between
// what the page holds, what the search index holds and what a selection returns.

const SKIP = ".cm-editor, button:not(.term), textarea, input, select, .pop, .sr-only, .feedback, .notes";
const BLOCK = "p, li, td, th, h2, h3, h4, .ln, figcaption, .cell";

function textNodes(root: Element): Text[] {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement?.closest(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const out: Text[] = [];
  while (walker.nextNode()) out.push(walker.currentNode as Text);
  return out;
}

const squash = (s: string) => s.replace(/\s+/g, "");

function occurrences(text: string, needle: string): number[] {
  const out: number[] = [];
  for (let at = text.indexOf(needle); at >= 0; at = text.indexOf(needle, at + 1)) out.push(at);
  return out;
}

type Char = [Text, number];

function squashed(root: Element): { text: string; chars: Char[] } {
  const chars: Char[] = [];
  let text = "";
  for (const node of textNodes(root))
    for (let i = 0; i < node.data.length; i++)
      if (/\S/.test(node.data[i])) {
        chars.push([node, i]);
        text += node.data[i];
      }
  return { text, chars };
}

function between(chars: Char[], from: number, to: number): Range {
  const range = document.createRange();
  range.setStart(...chars[from]);
  const [last, i] = chars[to - 1];
  range.setEnd(last, i + 1);
  return range;
}

/** The nth place of the quote in the element, or null when the text is no longer there. */
export function locate(root: Element, quote: string, nth = 0): Range | null {
  const needle = squash(quote);
  if (!needle) return null;
  const { text, chars } = squashed(root);
  const at = occurrences(text, needle)[nth];
  return at === undefined ? null : between(chars, at, at + needle.length);
}

/** The words between \u0002 and \u0003 of a search result, where the element shows that piece of text. */
function locateWords(root: Element, snippet: string): Range[] {
  const pieces = snippet.split(/[\u0002\u0003]/).map(squash); // every second piece is a word found
  const { text, chars } = squashed(root);
  let at = text.indexOf(pieces.join(""));
  if (at < 0) return [];
  const out: Range[] = [];
  pieces.forEach((p, k) => {
    if (k % 2 && p) out.push(between(chars, at, at + p.length));
    at += p.length;
  });
  return out;
}

export interface Picked { section: string; title: string; quote: string; nth: number; right: number; bottom: number }

/** What the learner marked in the chapter: the part of the selection that lies in one section. */
export function picked(): Picked | null {
  const sel = window.getSelection();
  if (!sel || sel.isCollapsed || sel.rangeCount === 0) return null;
  const range = sel.getRangeAt(0);
  const from = range.startContainer instanceof Element ? range.startContainer : range.startContainer.parentElement;
  const root = from?.closest<HTMLElement>("[data-sec]");
  if (!root) return null;
  let quote = "";
  let before = "";
  let block: Element | null = null;
  let done = false;
  for (const node of textNodes(root)) {
    if (!range.intersectsNode(node)) {
      if (!done && !quote) before += node.data;
      continue;
    }
    const start = node === range.startContainer ? range.startOffset : 0;
    const end = node === range.endContainer ? range.endOffset : node.data.length;
    if (!quote) before += node.data.slice(0, start);
    const own = node.parentElement?.closest(BLOCK) ?? null;
    if (quote && own !== block && !quote.endsWith("\n")) quote += "\n";
    block = own;
    quote += node.data.slice(start, end);
    done = true;
  }
  quote = quote.trim();
  const needle = squash(quote);
  if (!needle) return null;
  const whole = textNodes(root).map((n) => squash(n.data)).join("");
  const nth = Math.max(0, occurrences(whole, needle).findIndex((at) => at >= squash(before).length));
  const rects = range.getClientRects();
  const end = rects[rects.length - 1] ?? range.getBoundingClientRect();
  return { section: root.dataset.sec ?? "", title: root.dataset.title ?? "", quote, nth, right: end.right, bottom: end.bottom + window.scrollY };
}

/** Marks ranges without touching the page's elements; a browser that cannot do it shows the plain text. */
export function paint(name: "note" | "found", ranges: Range[]) {
  if (!("highlights" in CSS)) return;
  if (ranges.length) CSS.highlights.set(name, new Highlight(...ranges));
  else CSS.highlights.delete(name);
}

let wanted: { anchor: string; snippet: string } | null = null;
let fade = 0;

/** The search result to show when the reader arrives at this anchor. */
export function lookFor(anchor: string, snippet: string) {
  wanted = { anchor, snippet };
}

/** Scrolls to an element of the chapter, and to the words looked for in it. */
export function arrive(anchor: string, el: Element) {
  const snippet = wanted?.anchor === anchor ? wanted.snippet : "";
  wanted = null;
  const words = snippet ? locateWords(el.closest("[data-sec]") ?? el.closest("section") ?? el, snippet) : [];
  window.clearTimeout(fade);
  paint("found", words);
  if (!words.length) return el.scrollIntoView();
  window.scrollTo(0, window.scrollY + words[0].getBoundingClientRect().top - window.innerHeight / 3);
  fade = window.setTimeout(() => paint("found", []), 6000);
}
