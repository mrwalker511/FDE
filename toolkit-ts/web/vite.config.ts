import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// During `npm run web:dev`, Vite serves the page and forwards /api to the demo server.
export default defineConfig({
  root: "web",
  plugins: [react()],
  server: { proxy: { "/api": "http://127.0.0.1:5174" } },
  build: { outDir: "dist", emptyOutDir: true },
});
