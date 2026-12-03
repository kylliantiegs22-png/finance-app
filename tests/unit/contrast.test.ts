import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { over, parseColor, ratio } from '../../src/logic/contrast';

const css = readFileSync('src/styles/tokens.css', 'utf8');

/** Read the custom properties of one theme block (light = :root). */
function tokens(block: 'root' | 'dark'): Record<string, string> {
  const start = block === 'root' ? css.indexOf(':root {') : css.indexOf("[data-theme='dark'] {");
  const body = css.slice(start, css.indexOf('\n}', start));
  const out: Record<string, string> = {};
  for (const m of body.matchAll(/--([a-z0-9-]+):\s*([^;]+);/gi)) out[m[1]] = m[2].trim();
  return out;
}
const resolve = (t: Record<string, string>, base: Record<string, string>, k: string): string => {
  let v = t[k] ?? base[k];
  const ref = /^var\(--([a-z0-9-]+)\)$/.exec(v ?? '');
  return ref ? resolve(t, base, ref[1]) : v;
};

describe('colour maths', () => {
  it('matches the WCAG reference values', () => {
    expect(ratio(parseColor('#000'), parseColor('#fff'))).toBeCloseTo(21, 1);
    expect(ratio(parseColor('#777'), parseColor('#fff'))).toBeCloseTo(4.48, 1);
  });
  it('composites translucent colours', () => {
    const c = over(parseColor('rgba(255,255,255,0.5)'), parseColor('#000000'));
    expect(Math.round(c.r)).toBe(128);
  });
});

/**
 * Text on a frosted surface sits over the backdrop light. The worst case for light text is the brightest
 * point of the aurora under the glass fill, so composite: bg -> aurora peak -> glass, then check every
 * text colour we use against that.
 */
describe.each([
  ['dark', 'dark'],
  ['light', 'root'],
] as const)('%s theme: text stays AA on translucent surfaces', (_name, block) => {
  const base = tokens('root');
  const t = block === 'dark' ? { ...base, ...tokens('dark') } : base;
  const get = (k: string) => parseColor(resolve(t, base, k));
  const bg = get('bg');
  const peak = over(get('aurora-peak'), bg);
  const surfaces: [string, ReturnType<typeof over>][] = [
    ['plain page', bg],
    ['aurora peak', peak],
    ['card (glass over bg)', over(get('glass'), bg)],
    ['card (glass over aurora peak)', over(get('glass'), peak)],
    ['bar / sheet (glass-strong over aurora peak)', over(get('glass-strong'), peak)],
    ['surface over aurora peak', over(get('surface'), peak)],
  ];
  const texts = ['text', 'muted', 'link'];
  for (const [label, surface] of surfaces)
    for (const k of texts) {
      it(`${k} on ${label} is at least 4.5:1`, () => {
        expect(ratio(get(k), surface)).toBeGreaterThanOrEqual(4.5);
      });
    }
  it('feedback colours stay readable on their tinted sheets', () => {
    const okSheet = over(get('fb-ok'), over(get('glass-strong'), peak));
    const badSheet = over(get('fb-bad'), over(get('glass-strong'), peak));
    expect(ratio(get('success-text'), okSheet)).toBeGreaterThanOrEqual(4.5);
    expect(ratio(get('error-text'), badSheet)).toBeGreaterThanOrEqual(4.5);
    expect(ratio(get('text'), okSheet)).toBeGreaterThanOrEqual(4.5);
    expect(ratio(get('text'), badSheet)).toBeGreaterThanOrEqual(4.5);
  });
});
