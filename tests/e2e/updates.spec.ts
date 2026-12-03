import { expect, test } from '@playwright/test';
import { execSync } from 'node:child_process';
import { createReadStream, existsSync, statSync } from 'node:fs';
import { createServer, type Server } from 'node:http';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

/**
 * Returning visitors must get new versions even though the host (GitHub Pages) lets browsers reuse files
 * for 10 minutes, and a new version must never reload the page in the middle of a lesson.
 * Two real builds (v1, v2) are served from one port that switches between them, with Pages-like headers.
 */
const MIME: Record<string, string> = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.wav': 'audio/wav' };
const root = mkdtempSync(path.join(tmpdir(), 'tally-upd-'));
let live = 'v1';
let server: Server;
let port = 0;

test.beforeAll(async () => {
  for (const id of ['v1', 'v2']) execSync(`npx vite build --outDir ${path.join(root, id)} --emptyOutDir`, { env: { ...process.env, BUILD_ID: id }, stdio: 'ignore' });
  server = createServer((req, res) => {
    const url = new URL(req.url ?? '/', 'http://x');
    let file = path.join(root, live, url.pathname === '/' ? 'index.html' : url.pathname);
    if (!existsSync(file) || !statSync(file).isFile()) {
      res.writeHead(404);
      return res.end();
    }
    const st = statSync(file);
    res.writeHead(200, {
      'Content-Type': MIME[path.extname(file)] ?? 'application/octet-stream',
      'Cache-Control': 'max-age=600', // what GitHub Pages sends
      'Last-Modified': st.mtime.toUTCString(),
      ETag: `"${st.size}-${st.mtimeMs}"`,
    });
    createReadStream(file).pipe(res);
  });
  await new Promise<void>((r) => server.listen(0, r));
  port = (server.address() as { port: number }).port;
});
test.afterAll(() => server?.close());

// Reading the page while it is mid-reload throws; treat that as "not yet".
const build = (page: import('@playwright/test').Page) =>
  page.evaluate(() => document.documentElement.dataset.build).catch(() => null);
async function swUpdate(page: import('@playwright/test').Page) {
  await page.evaluate(async () => {
    const r = await navigator.serviceWorker.getRegistration();
    await r?.update(); // what the browser does when a returning visitor opens the app
  });
}

test('a new version reaches a returning visitor despite 10-minute file caching', async ({ page }) => {
  live = 'v1';
  const url = `http://localhost:${port}/`;
  await page.goto(url);
  await page.evaluate(() => localStorage.setItem('tally.v1', JSON.stringify({ v: 1, onboarded: true, xp: 5 })));
  await page.reload();
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await expect.poll(() => page.evaluate(() => !!navigator.serviceWorker.controller)).toBe(true);
  expect(await build(page)).toBe('v1');

  live = 'v2'; // a deploy happens
  await swUpdate(page);
  await expect.poll(() => build(page), { timeout: 20000 }).toBe('v2'); // reloaded itself into the new version
  expect(await page.evaluate(() => JSON.parse(localStorage.getItem('tally.v1')!).xp)).toBe(5); // progress untouched
});

test('a new version never reloads the page mid-lesson; it waits until the learner is back on a main screen', async ({ page }) => {
  live = 'v1';
  const url = `http://localhost:${port}/`;
  await page.goto(url);
  await page.evaluate(() => localStorage.setItem('tally.v1', JSON.stringify({ v: 1, onboarded: true, xp: 5 })));
  await page.reload();
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await expect.poll(() => page.evaluate(() => !!navigator.serviceWorker.controller)).toBe(true);

  await page.evaluate(() => (location.hash = '#/play/lesson/1.1'));
  await expect(page.getByTestId('session')).toBeVisible();
  live = 'v2';
  await swUpdate(page);
  await page.waitForTimeout(4000); // plenty of time for the new worker to install and activate
  expect(await build(page)).toBe('v1'); // still the old page: the lesson was not thrown away
  await expect(page.getByTestId('session')).toBeVisible();

  await page.evaluate(() => (location.hash = '#/')); // learner leaves the lesson
  await expect.poll(() => build(page), { timeout: 15000 }).toBe('v2');
});

test('an app that is resumed from the background checks for a new version on its own', async ({ page }) => {
  live = 'v1';
  const url = `http://localhost:${port}/`;
  await page.goto(url);
  await page.evaluate(() => localStorage.setItem('tally.v1', JSON.stringify({ v: 1, onboarded: true, xp: 5 })));
  await page.reload();
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await expect.poll(() => page.evaluate(() => !!navigator.serviceWorker.controller)).toBe(true);
  expect(await build(page)).toBe('v1');
  live = 'v2';
  // the phone brings the app back to the foreground: no navigation, no manual update call
  await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
  await expect.poll(() => build(page), { timeout: 20000 }).toBe('v2');
});
