/**
 * Tests load your code from the problem's own folder. With SOLUTIONS=1 (npm run
 * test:solutions) they load the reference answers from solutions/ instead.
 */
export async function load<T>(testFileUrl: string, file: string): Promise<T> {
  const url = process.env["SOLUTIONS"]
    ? new URL(`./solutions/${file}`, import.meta.url)
    : new URL(`./${file}`, testFileUrl);
  return (await import(url.href)) as T;
}
