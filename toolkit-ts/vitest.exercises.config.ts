import { defineConfig } from "vitest/config";

// The module exercises. Their tests fail on the stubs until you've written the code.
export default defineConfig({ test: { include: ["exercises/**/*.test.ts"] } });
