import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

// Everything is bundled locally: the reader works offline after one install.
export default defineConfig({
  plugins: [react()],
  build: { outDir: "dist", emptyOutDir: true, sourcemap: false },
  test: { environment: "jsdom", include: ["test/**/*.test.ts?(x)"], setupFiles: ["test/setup.ts"], restoreMocks: true, css: true },
});
