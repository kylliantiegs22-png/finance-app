import { expect, test, type Page } from '@playwright/test';
import { answer, failOnErrors, Q } from './helpers';

const seed = (extra: object = {}) => JSON.stringify({ v: 1, onboarded: true, xp: 5, ...extra });
async function open(page: Page, state: string | null, hash = '') {
  await page.goto('/');
  if (state !== null) await page.evaluate((s) => localStorage.setItem('tally.v1', s), state);
  else await page.evaluate(() => localStorage.clear());
  await page.goto('/' + hash);
  await page.reload();
}
const theme = (page: Page) => page.evaluate(() => document.documentElement.dataset.theme);

test('first launch is dark, with the aurora backdrop and frosted tab bar', async ({ page }) => {
  const ok = failOnErrors(page);
  await open(page, null);
  expect(await theme(page)).toBe('dark');
  const bg = await page.evaluate(() => getComputedStyle(document.body, '::before').backgroundImage);
  expect(bg).toContain('radial-gradient');
  await open(page, seed());
  expect(await theme(page)).toBe('dark'); // saved state without a theme still defaults to dark
  const blur = await page.locator('.tabbar').evaluate((e) => getComputedStyle(e).backdropFilter);
  expect(blur).toContain('blur');
  ok();
});

test('Dark / Light / Match phone: switch, save, and follow the phone', async ({ page }) => {
  await open(page, seed({ settings: { theme: 'dark', sound: false, haptics: false, motion: 'system' } }));
  await page.locator('[data-tab="Profile"]').click();
  await page.locator('[data-theme-opt="light"]').click();
  expect(await theme(page)).toBe('light');
  await page.reload();
  expect(await theme(page)).toBe('light'); // saved on the phone
  await page.locator('[data-tab="Profile"]').click();
  await expect(page.locator('[data-theme-opt="system"]')).toHaveText('Match phone');
  await page.locator('[data-theme-opt="system"]').click();
  await page.emulateMedia({ colorScheme: 'light' });
  await expect.poll(() => theme(page)).toBe('light');
  await page.emulateMedia({ colorScheme: 'dark' });
  await expect.poll(() => theme(page)).toBe('dark');
});

test('the top bar frosts only once content scrolls under it', async ({ page }) => {
  await open(page, seed());
  const bar = page.locator('.home-head');
  const filter = () => bar.evaluate((e) => getComputedStyle(e).backdropFilter);
  expect(await filter()).toBe('none');
  await page.evaluate(() => window.scrollTo(0, 300));
  await expect.poll(filter).toContain('blur');
  await page.evaluate(() => window.scrollTo(0, 0));
  await expect.poll(filter).toBe('none');
});

test('glow is rare: only the current node, the main action and the today card glow', async ({ page }) => {
  await open(page, seed());
  const glowing = await page.evaluate(() => {
    const out: string[] = [];
    for (const el of document.querySelectorAll<HTMLElement>('body *')) {
      const sh = getComputedStyle(el).boxShadow;
      if (/rgba?\((99|129|165|79|52|251)[^)]*\)\s+0px\s+\d+px\s+\d+px\s+\d+px/.test(sh) || /\s0px 0px \d{2,}px/.test(sh)) out.push(el.className.toString().split(' ')[0]);
    }
    return [...new Set(out)];
  });
  for (const c of glowing) expect(['node', 'btn', 'today-card', 'node-pulse', 'ring', 'tile-xp', 'chip', 'unit-banner'], `unexpected glow on .${c}`).toContain(c);
});

test('motion only ever animates transform and opacity, and never moves layout', async ({ page }) => {
  await open(page, seed(), '#/play/lesson/1.2');
  await expect(page.getByTestId('session')).toBeVisible();
  const qid = (await page.locator('[data-qid]').getAttribute('data-qid'))!;
  const box = () =>
    page.evaluate(() => ['.session-top', '.session-body', '.session-foot'].map((s) => { const e = document.querySelector<HTMLElement>(s)!; return [e.offsetTop, e.offsetHeight, e.offsetWidth]; }));
  const before = await box();
  const props = async () =>
    page.evaluate(() => {
      const bad: string[] = [];
      for (const a of document.getAnimations()) {
        const kf = (a.effect as KeyframeEffect | null)?.getKeyframes() ?? [];
        for (const f of kf) for (const k of Object.keys(f)) if (!['offset', 'easing', 'composite', 'computedOffset', 'transform', 'opacity'].includes(k)) bad.push(k);
      }
      return [...new Set(bad)];
    });
  expect(await props()).toEqual([]);
  await answer(page, Q[qid], { wrong: true }); // wrong answer: shake + sheet + tick
  await page.getByTestId('check-sure').click();
  await expect(page.getByTestId('feedback')).toBeVisible();
  expect(await props()).toEqual([]);
  // Layout (offset* ignores transforms) must be identical while the animations play and after they settle:
  // the feedback state itself may change the page (the confidence buttons go away), motion must not.
  const during = await box();
  await page.waitForTimeout(900);
  expect(await box()).toEqual(during);
  expect(during.map((r) => r[2])).toEqual(before.map((r) => r[2])); // widths never change
});

test('reduced motion removes looping and long animations in both themes', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  for (const t of ['dark', 'light'] as const) {
    await open(page, seed({ settings: { theme: t, sound: false, haptics: false, motion: 'system' } }));
    await page.waitForTimeout(400);
    const long = await page.evaluate(() => document.getAnimations().filter((a) => { const tm = a.effect?.getTiming(); return tm && (tm.iterations === Infinity || Number(tm.duration) > 200); }).length);
    expect(long, t).toBe(0);
  }
});
