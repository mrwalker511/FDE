# TS6. Shipping TypeScript

*[TypeScript track](README.md) · Week 11 · Steps: [week 11, TypeScript track](../week-11.md#typescript-track) · Previous: [TS5](ts5-customer-front-end.md)*

**Goal:** put a TypeScript service in a small, safe container that installs the same packages every time and stops cleanly.

## Lesson

### Pin the runtime and the packages

Use a Node release marked LTS for anything that runs for a customer. On Dec 26, 2026 those are Node 26 and Node 24, with 22 also still LTS ([Node.js releases](https://nodejs.org/en/about/previous-releases)). The toolkit's `.nvmrc` says `26`, its `package.json` says `"engines": { "node": ">=24.12" }` because that's when running `.ts` files became stable, and its image starts `FROM node:26-slim`.

Install from the lockfile, not from `package.json`. `npm ci` needs `package-lock.json`, "will exit with an error, instead of updating the package lock" when the two disagree, removes any existing `node_modules` first, and "will never write to `package.json` or any of the package-locks" ([npm ci docs](https://docs.npmjs.com/cli/v11/commands/npm-ci)). So the image gets exactly the versions your tests ran against. Commit the lockfile, and use `npm install` only when you mean to change it.

### Compile for the container

In development, Node runs the `.ts` files directly. For the image, `npm run build` runs `tsc -p tsconfig.build.json`, which type-checks once more and writes plain JavaScript to `dist/`. The setting `rewriteRelativeImportExtensions` turns `import "./server.ts"` into `import "./server.js"` on the way out, so the same imports work in both. The image then needs no TypeScript at all.

### A multi-stage image

[`toolkit-ts/deploy/Dockerfile`](../../toolkit-ts/deploy/Dockerfile) has two stages. The first installs everything, builds, and prunes the dev dependencies. The second copies only `package.json`, the remaining `node_modules` and `dist/`. The compiler, the test runner and the source stay behind in the first stage, which is the point of a multi-stage build: "intermediate artifacts are left behind, and not saved in the final image" ([Docker docs](https://docs.docker.com/build/building/multi-stage/)).

Three settings come from the Node Docker image's own [best practices](https://github.com/nodejs/docker-node/blob/main/docs/BestPractices.md):

1. **`NODE_ENV=production`.**
2. **Run as the `node` user.** "You want to run the container as an unprivileged user whenever possible", and the image ships a `node` user for it.
3. **Start with `node`, not `npm start`.** Starting Node directly means signals such as `SIGTERM` reach the Node process instead of npm.

### Stop cleanly

That page also warns that "Node.js was not designed to run as PID 1", the first process in a container, which gets no default handling for signals. When Cloud Run or Docker stops a container it sends `SIGTERM`, then kills it after a grace period. A server that ignores `SIGTERM` gets killed mid-request. So [`src/mcp/main.ts`](../../toolkit-ts/src/mcp/main.ts) handles it: stop taking new connections, finish the ones in flight, exit.

### Secrets and dependencies

Secrets come from the runtime, as in week 11's lesson: Secret Manager secrets exposed as environment variables, never baked into the image or the repo. And every package you install is code you run. Keep the list short, read what a new dependency pulls in (`npm ls --all`), and run `npm audit` before a release.

## Worked example: what the `SIGTERM` handler buys you

Build and start the toolkit's image, check it answers, then stop it and time the stop:

```bash
cd ~/code/FDE/toolkit-ts && npm run docker-build
docker run -d --name mcp -p 8000:8000 fdekit-ts:local
scripts/smoke-mcp.sh http://127.0.0.1:8000/mcp
time docker stop mcp && docker inspect mcp --format '{{.State.ExitCode}}'
docker rm mcp
```

With the handler, `docker stop` returns in well under a second and the exit code is `0`. Now delete the `process.once("SIGTERM", ...)` line, rebuild and repeat: the stop takes about ten seconds, Docker's default grace period, and the exit code is `137`, which means the process was killed. On a platform that stops and starts copies as traffic changes, those ten seconds and any half-finished requests happen on every scale-down.

## Self-check

1. What does `npm ci` do that `npm install` doesn't, and why use it in a Dockerfile?

    <details><summary>Answer</summary>

    It installs exactly what the lockfile says, fails if `package.json` and the lockfile disagree, starts from an empty `node_modules`, and never edits either file. The image gets the same versions the tests ran against, every build.

    </details>

2. The final image has no `typescript` package. How does it run code written in TypeScript?

    <details><summary>Answer</summary>

    The build stage compiles it to JavaScript in `dist/`, with `.ts` imports rewritten to `.js`. Only `dist/` and the production dependencies are copied into the final stage.

    </details>

3. Why `CMD ["node", "dist/src/mcp/main.js"]` and not `CMD ["npm", "start"]`?

    <details><summary>Answer</summary>

    Starting Node directly means `SIGTERM` and `SIGINT` reach the Node process, as the Node image's best practices say, so the server can shut down cleanly. It also leaves npm out of the running container.

    </details>

4. `docker stop` takes ten seconds and the exit code is 137. What's happening, and what's the fix?

    <details><summary>Answer</summary>

    The process ignored `SIGTERM`, so Docker waited out its grace period and killed it (137 is a kill). Handle `SIGTERM`: close the server, let in-flight requests finish, then exit.

    </details>

5. A teammate adds a package to format dates and it pulls in 40 more. What do you check before you ship?

    <details><summary>Answer</summary>

    Whether you need it at all (the built-in `Intl.DateTimeFormat` may do), what it pulls in (`npm ls --all`), whether `npm audit` reports anything, and that the lockfile change is in the pull request so a reviewer sees it.

    </details>
