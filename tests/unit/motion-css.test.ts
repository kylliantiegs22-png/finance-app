import { describe, expect, it } from 'vitest';
import { readdirSync, readFileSync } from 'node:fs';

/** Motion must never change layout: only transform and opacity may animate. */
const files = readdirSync('src/styles').filter((f) => f.endsWith('.css'));
const SAFE = new Set(['transform', 'opacity']);

function keyframes(css: string): { name: string; props: Set<string> }[] {
  const out: { name: string; props: Set<string> }[] = [];
  for (const m of css.matchAll(/@keyframes\s+([\w-]+)\s*\{/g)) {
    let depth = 1;
    let i = m.index! + m[0].length;
    const start = i;
    while (depth && i < css.length) depth += css[i] === '{' ? 1 : css[i] === '}' ? -1 : 0, i++;
    const body = css.slice(start, i - 1);
    const props = new Set<string>();
    for (const d of body.matchAll(/([a-z-]+)\s*:\s*[^;{}]+;?/gi)) if (!/^\d|from|to/.test(d[1])) props.add(d[1]);
    out.push({ name: m[1], props });
  }
  return out;
}

describe.each(files)('%s', (file) => {
  const css = readFileSync(`src/styles/${file}`, 'utf8');
  it('every keyframe animates only transform and opacity', () => {
    for (const k of keyframes(css)) {
      const bad = [...k.props].filter((p) => !SAFE.has(p) && p !== 'animation-timing-function');
      expect(bad, `@keyframes ${k.name}`).toEqual([]);
    }
  });
  it('every transition lists only transform and opacity', () => {
    for (const m of css.matchAll(/(?<![-\w])transition(?:-property)?\s*:\s*([^;]+);/g)) {
      const props = m[1]
        .split(',')
        .map((p) => p.trim().split(/\s+/)[0])
        .filter((p) => !/^[\d.]/.test(p));
      const bad = props.filter((p) => !SAFE.has(p) && !/^(none|var\()/.test(p));
      expect(bad, `transition: ${m[1]}`).toEqual([]);
    }
  });
});

describe('reduced motion', () => {
  const all = files.map((f) => readFileSync(`src/styles/${f}`, 'utf8')).join('\n');
  it('has both the system query and the manual switch', () => {
    expect(all).toMatch(/@media \(prefers-reduced-motion: reduce\)/);
    expect(all).toMatch(/\[data-motion='reduced'\]/);
  });
});
