import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "@fontsource/literata/400.css";
import "@fontsource/literata/400-italic.css";
import "@fontsource/literata/600.css";
import "@fontsource/literata/700.css";
import "@fontsource-variable/archivo/wdth.css";
import "@fontsource/jetbrains-mono/400.css";
import "@fontsource/jetbrains-mono/600.css";
import "./styles/tokens.css";
import "./styles/base.css";
import "./styles/reader.css";
import "./styles/lab.css";
import "./styles/practice.css";
import "./styles/flow.css";
import "./styles/memory.css";
import "./styles/viz.css";
import "./styles/print.css";
import { App } from "./App";
import { reloadAfterUpdate } from "./later";

reloadAfterUpdate();

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
