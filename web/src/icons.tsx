/** The StackLab mark: an S made of two stacked frames; the amber one is the frame on top. */
export const Mark = () => (
  <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="var(--amber)" d="M3.3 1.5H20.7A1.3 1.3 0 0 1 22 2.8V4.7A1.3 1.3 0 0 1 20.7 6H7V8.4H2V2.8A1.3 1.3 0 0 1 3.3 1.5Z" /><path fill="currentColor" d="M2 9.8H20.7A1.3 1.3 0 0 1 22 11.1V21.2A1.3 1.3 0 0 1 20.7 22.5H3.3A1.3 1.3 0 0 1 2 21.2V19.3A1.3 1.3 0 0 1 3.3 18H17V14.3H3.3A1.3 1.3 0 0 1 2 13Z" /></svg>
);

// Line icons drawn for StackLab (24 px grid, 1.6 px stroke).
const base = { fill: "none", stroke: "currentColor", strokeWidth: 1.6, strokeLinecap: "round" as const, strokeLinejoin: "round" as const, viewBox: "0 0 24 24" };

export const IconHome = () => (
  <svg {...base} aria-hidden="true"><path d="M4 10.5 12 4l8 6.5V20H4z" /><path d="M9.5 20v-5h5v5" /></svg>
);
export const IconBook = () => (
  <svg {...base} aria-hidden="true"><path d="M4 5.5C6.5 4.5 9.5 4.5 12 6c2.5-1.5 5.5-1.5 8-.5V19c-2.5-1-5.5-1-8 .5-2.5-1.5-5.5-1.5-8-.5z" /><path d="M12 6v13.5" /></svg>
);
export const IconBench = () => (
  <svg {...base} aria-hidden="true"><rect x="3.5" y="4.5" width="17" height="15" rx="1.5" /><path d="M9 4.5v15M9 12h11.5" /></svg>
);
export const IconPath = () => (
  <svg {...base} aria-hidden="true"><circle cx="6" cy="6" r="2" /><circle cx="18" cy="12" r="2" /><circle cx="6" cy="18" r="2" /><path d="M8 6h4a4 4 0 0 1 4 4v0M16 14v0a4 4 0 0 1-4 4H8" /></svg>
);
export const IconSearch = () => <svg {...base} aria-hidden="true"><circle cx="10.5" cy="10.5" r="6" /><path d="M15 15l5 5" /></svg>;
export const IconNote = () => <svg {...base} aria-hidden="true"><path d="M5 4.500h14v10l-5 5H5z" /><path d="M19 14.500h-5v5M8.500 9h7M8.500 12.500h4" /></svg>;
export const IconMoon = () => <svg {...base} aria-hidden="true"><path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z" /></svg>;
export const IconSun = () => (
  <svg {...base} aria-hidden="true"><circle cx="12" cy="12" r="4" /><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M5.2 18.8l1.4-1.4M17.4 6.6l1.4-1.4" /></svg>
);
export const IconPuzzle = () => (
  <svg {...base} aria-hidden="true"><path d="M4.500 8.500h4.200a2.300 2.300 0 1 1 4.600 0h4.200v4.200a2.300 2.300 0 1 1 0 4.600v2.200h-13z" /></svg>
);
export const IconRepeat = () => (
  <svg {...base} aria-hidden="true"><path d="M5 11a7 7 0 0 1 12.500-4.200L20 9M20 4.500V9h-4.500M19 13a7 7 0 0 1-12.500 4.200L4 15M4 19.500V15h4.500" /></svg>
);
export const IconUser = () => (
  <svg {...base} aria-hidden="true"><circle cx="12" cy="8.5" r="3.7" /><path d="M4.8 20c.9-3.700 3.700-5.600 7.200-5.600s6.300 1.900 7.200 5.600" /></svg>
);
export const IconPlay = () => <svg {...base} aria-hidden="true"><path d="M7 5l12 7-12 7z" /></svg>;
export const IconStep = () => <svg {...base} aria-hidden="true"><path d="M5 5l9 7-9 7zM17 5v14" /></svg>;
export const IconBack = () => <svg {...base} aria-hidden="true"><path d="M19 5l-9 7 9 7zM7 5v14" /></svg>;
export const IconFirst = () => <svg {...base} aria-hidden="true"><path d="M18 5l-8 7 8 7M6 5v14" /></svg>;
export const IconLast = () => <svg {...base} aria-hidden="true"><path d="M6 5l8 7-8 7M18 5v14" /></svg>;
export const IconReset = () => <svg {...base} aria-hidden="true"><path d="M4.5 12a7.5 7.5 0 1 0 2.2-5.3M4.5 4.5v4h4" /></svg>;
export const IconCheck = () => <svg {...base} aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>;
export const IconDoc = () => <svg {...base} aria-hidden="true"><path d="M7 3.5h7l4 4V20.5H7z" /><path d="M14 3.5v4h4M9.5 12h6M9.5 15.5h6" /></svg>;
