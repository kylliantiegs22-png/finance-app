import { expect, test, type Page } from '@playwright/test';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { failOnErrors, onboard, playSession, readNum } from './helpers';

type Unit = { id: number; title: string; prereqs: number[]; lessons: { id: string }[] };
const course: { units: Unit[] } = JSON.parse(readFileSync(join(import.meta.dirname, '..', '..', 'content', 'course.json'), 'utf8'));

/** The prerequisite rule from docs/curriculum.md: a unit opens when every prerequisite unit's check is passed. */
const expectedUnlocked = (passed: Set<number>) => Object.fromEntries(course.units.map((u) => [u.id, u.prereqs.every((p) => passed.has(p))]));

async function expectUnlockState(page: Page, passed: Set<number>) {
  const want = expectedUnlocked(passed);
  for (const u of course.units) {
    await expect(page.getByTestId(`unit-${u.id}`), `unit ${u.id} unlocked=${want[u.id]} after passing [${[...passed].join(',')}]`).toHaveAttribute('data-unlocked', String(want[u.id]));
  }
}

async function openNode(page: Page, id: string) {
  const node = page.locator(`[data-node="${id}"]`);
  await node.scrollIntoViewIfNeeded();
  await expect(node, `node ${id} should be the current step`).toHaveAttribute('data-state', 'current');
  await node.click();
  await page.getByTestId('node-start').click();
  await expect(page.getByTestId('session')).toBeVisible();
}

test('play the whole course in prerequisite order: 96 lessons, 12 reviews, 12 unit checks, reload and offline', async ({ page, context }) => {
  test.setTimeout(30 * 60_000);
  const noErrors = failOnErrors(page);
  await page.clock.install({ time: new Date('2026-11-24T08:00:00') });
  await page.goto('/');
  await onboard(page);

  const passed = new Set<number>();
  await expectUnlockState(page, passed);

  for (const unit of course.units) {
    // the unit must be open (its prerequisites passed) before we touch it, and no earlier than that
    await expect(page.getByTestId(`unit-${unit.id}`)).toHaveAttribute('data-unlocked', 'true');
    for (const l of unit.lessons) {
      await openNode(page, l.id);
      await playSession(page);
      await expect(page.getByTestId('complete')).toBeVisible();
      await page.getByTestId('complete-continue').click();
      await expect(page.locator(`[data-node="${l.id}"]`)).toHaveAttribute('data-state', 'done');
    }
    await openNode(page, `${unit.id}.review`);
    await playSession(page);
    await expect(page.getByTestId('complete')).toBeVisible();
    await page.getByTestId('complete-continue').click();

    // unit check: answer everything correctly
    await openNode(page, `${unit.id}.check`);
    await playSession(page);
    await expect(page.getByTestId('unit-win')).toBeVisible();
    await page.getByTestId('win-continue').click();
    passed.add(unit.id);
    await expect(page.getByTestId(`unit-${unit.id}`)).toContainText('Mastered');
    await expectUnlockState(page, passed);
    console.log(`unit ${unit.id} done (${unit.title})`);
  }

  // every node on the path is done, and it all survives a reload
  const xp = await readNum(page, 'xp');
  expect(xp).toBeGreaterThan(0);
  await page.reload();
  await expect(page.getByTestId('path')).toBeVisible();
  expect(await readNum(page, 'xp')).toBe(xp);
  for (const unit of course.units) {
    for (const id of [...unit.lessons.map((l) => l.id), `${unit.id}.review`, `${unit.id}.check`]) {
      await expect(page.locator(`[data-node="${id}"]`), `node ${id} after reload`).toHaveAttribute('data-state', 'done');
    }
  }
  await expectUnlockState(page, passed);
  await expect(page.getByTestId('storage-notice')).toHaveCount(0);

  // offline: the whole course is cached, and a late-unit lesson still opens
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload();
  await expect.poll(() => page.evaluate(() => !!navigator.serviceWorker.controller)).toBe(true);
  await context.setOffline(true);
  await page.reload();
  await expect(page.getByTestId('path')).toBeVisible();
  const last = course.units[course.units.length - 1];
  const lastId = last.lessons[last.lessons.length - 1].id;
  const node = page.locator(`[data-node="${lastId}"]`);
  await node.scrollIntoViewIfNeeded();
  await node.click();
  await page.getByTestId('node-start').click();
  await expect(page.getByTestId('session')).toBeVisible();
  await context.setOffline(false);
  noErrors();
});

test('units stay locked until their prerequisites are passed (Unit 3 needs Unit 2, Unit 12 needs Units 7 and 11)', async ({ page }) => {
  await page.clock.install({ time: new Date('2026-11-24T08:00:00') });
  await page.goto('/');
  await onboard(page);
  await expectUnlockState(page, new Set());
  for (const id of [3, 5, 6, 12]) await expect(page.getByTestId(`unit-${id}`)).toHaveAttribute('data-unlocked', 'false');
  // locked units show no playable nodes
  await expect(page.locator('[data-node="12.1"]')).toHaveCount(0);
});
