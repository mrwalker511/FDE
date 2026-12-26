import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    include: ["tests/**/*.test.ts"],
    coverage: {
      provider: "v8",
      include: ["src/**/*.ts", "web/src/api.ts", "examples/**/*.ts"],
      // main.ts only wires transports, and the Claude targets need a key; both are run by hand.
      exclude: ["src/mcp/main.ts"],
      thresholds: { lines: 80, functions: 80, branches: 75, statements: 80 },
    },
  },
});
