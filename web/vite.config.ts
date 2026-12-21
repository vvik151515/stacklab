import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Everything is bundled locally: the reader works offline after one install.
export default defineConfig({
  plugins: [react()],
  build: { outDir: "dist", emptyOutDir: true, sourcemap: false, chunkSizeWarningLimit: 1200 },
});
