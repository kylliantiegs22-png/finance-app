import { expect, test, type Page } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import { failOnErrors } from './helpers';

async function seedAndGo(page: Page, hash = '', state: object = { v: 1, onboarded: true, xp: 5 }) {
  await page.addInitScript((s) => {
    if (!sessionStorage.getItem('seeded')) {
      sessionStorage.setItem('seeded', '1');
      localStorage.setItem('tally.v1', s);
    }
  }, JSON.stringify(state));
  await page.goto('/' + hash);
}
const saved = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('tally.v1')!).ideas as { text: string; ctx: string; sent: boolean }[]);

test('note an idea from the path, see it in Profile, send it, mark it sent, and it survives a reload', async ({ page, context }) => {
  const ok = failOnErrors(page);
  await seedAndGo(page);
  await page.getByTestId('idea-open').click();
  const sheet = page.getByTestId('idea-sheet');
  await expect(sheet).toBeVisible();
  await expect(page.getByTestId('idea-ctx')).toHaveText('Saved with: Learn');
  // saving nothing is refused
  await page.getByTestId('idea-save').click();
  await expect(page.getByRole('alert')).toHaveText('Write something first.');
  await page.getByTestId('idea-text').fill('The reminder time runs off the screen');
  await page.waitForTimeout(450);
  await page.screenshot({ path: 'screenshots/idea-sheet.png' });
  const axe = await new AxeBuilder({ page }).include('[data-testid="idea-sheet"]').withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
  expect(axe.violations.map((v) => v.id)).toEqual([]);
  await page.getByTestId('idea-save').click();
  await expect(sheet).toHaveCount(0);
  expect((await saved(page))[0]).toMatchObject({ text: 'The reminder time runs off the screen', ctx: 'Learn', sent: false });

  await page.locator('[data-tab="Profile"]').click();
  const card = page.getByTestId('ideas-card');
  await expect(card.getByTestId('idea-row')).toHaveCount(1);
  await expect(card).toContainText('The reminder time runs off the screen');
  await card.scrollIntoViewIfNeeded();
  await page.screenshot({ path: 'screenshots/ideas-card.png' });
  const axe2 = await new AxeBuilder({ page }).include('[data-testid="ideas-card"]').withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
  expect(axe2.violations.map((v) => v.id)).toEqual([]);

  // edit it
  await card.getByRole('button', { name: 'Edit' }).click();
  await expect(page.getByTestId('idea-text')).toHaveValue('The reminder time runs off the screen');
  await page.getByTestId('idea-text').fill('The reminder time ran off the screen\nit is cut on the right');
  await page.getByTestId('idea-save').click();
  await expect(card).toContainText('it is cut on the right');

  // send: opens a ready-written GitHub issue in a new tab; nothing is marked sent until the owner says so
  const popup = context.waitForEvent('page');
  await context.route('https://github.com/**', (r) => r.fulfill({ status: 200, contentType: 'text/html', body: 'ok' }));
  await page.getByTestId('idea-send').click();
  const url = (await popup).url();
  expect(url).toMatch(/^https:\/\/github\.com\/kylliantiegs22-png\/finance-app\/issues\/new\?labels=feedback&title=Feedback/);
  expect(decodeURIComponent(url)).toContain('- [ ] (Learn, ');
  expect(decodeURIComponent(url)).toContain('it is cut on the right');
  expect((await saved(page))[0].sent).toBe(false);
  await page.getByTestId('idea-sent-yes').click();
  await expect(card.getByTestId('idea-send')).toHaveCount(0);
  await expect(card.locator('summary')).toContainText('Sent (1)');
  expect((await saved(page))[0].sent).toBe(true);

  await page.reload();
  await page.locator('[data-tab="Profile"]').click();
  await expect(page.getByTestId('ideas-card').locator('summary')).toContainText('Sent (1)');
  ok();
});

test('a note taken inside a lesson says which lesson and screen, and the lesson carries on', async ({ page }) => {
  const ok = failOnErrors(page);
  await seedAndGo(page, '#/play/lesson/1.2');
  await expect(page.getByTestId('session')).toBeVisible();
  await page.getByTestId('idea-open').click();
  await expect(page.getByTestId('idea-ctx')).toContainText(/^Saved with: Lesson 1\.2 · .+ · screen 1 of \d+/);
  await page.getByTestId('idea-text').fill('This question wording is confusing');
  await page.keyboard.press('Escape'); // closes without saving
  await expect(page.getByTestId('idea-sheet')).toHaveCount(0);
  expect((await saved(page)) ?? []).toEqual([]); // Escape saved nothing
  await expect(page.getByTestId('session')).toBeVisible();
  await page.getByTestId('idea-open').click();
  await page.getByTestId('idea-text').fill('This question wording is confusing');
  await page.getByTestId('idea-save').click();
  const ideas = await saved(page);
  expect(ideas).toHaveLength(1);
  expect(ideas[0].ctx).toMatch(/^Lesson 1\.2 · .+ · screen 1 of \d+/);
  await expect(page.getByTestId('session')).toBeVisible();
  ok();
});

for (const width of [320, 360, 390]) {
  test(`headers and the reminder time fit a ${width}px phone (nothing runs off the screen)`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    await seedAndGo(page);
    const noOverflow = async (label: string) => {
      const o = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, over: [...document.querySelectorAll('.home-head *, .page-head *, .field *, .idea-btn, .chip')].filter((e) => (e as HTMLElement).offsetParent && e.getBoundingClientRect().right > document.documentElement.clientWidth + 0.5).map((e) => e.className || e.tagName) }));
      expect(o.sw, label).toBeLessThanOrEqual(o.cw);
      expect(o.over, label).toEqual([]);
    };
    await noOverflow('Learn');
    for (const t of ['Review', 'Progress']) {
      await page.locator(`[data-tab="${t}"]`).click();
      await noOverflow(t);
    }
    await page.locator('[data-tab="Profile"]').click();
    await noOverflow('Profile');
    const time = page.locator('input[type="time"]');
    const box = (await time.boundingBox())!;
    expect(box.x).toBeGreaterThanOrEqual(0);
    expect(box.x + box.width).toBeLessThanOrEqual(width);
    const card = (await page.locator('section.card').first().boundingBox())!;
    expect(box.x + box.width).toBeLessThanOrEqual(card.x + card.width);
    expect(box.height).toBeGreaterThanOrEqual(44);
    if (width === 360) await page.screenshot({ path: 'screenshots/profile-time.png' });
  });
}
