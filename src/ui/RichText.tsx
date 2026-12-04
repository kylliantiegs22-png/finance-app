import { useState } from 'react';
import { tokenize, type Token } from '../content/text';
import { facts, glossary } from '../lib/content';

/** Renders lesson markup: **bold**, [[glossary term]] (tap to define), {{fact}}. */
export function RichText({ text, className }: { text: string; className?: string }) {
  const [open, setOpen] = useState<string | null>(null);
  const toks = tokenize(text, facts);
  const render = (list: Token[], pre: string) =>
    list.map((t, k) => {
      const i = `${pre}${k}`;
      return t.t === 'text' ? (
        <span key={i}>{t.v}</span>
      ) : t.t === 'bold' ? (
        <strong key={i}>{render(t.kids, `${i}.`)}</strong>
      ) : (
          <span key={i} className="term-wrap">
            <button
              type="button"
              className="term"
              aria-expanded={open === t.key + i}
              aria-describedby={open === t.key + i ? `term-${t.key.replace(/\W/g, '-')}-${i}` : undefined}
              onClick={() => setOpen(open === t.key + i ? null : t.key + i)}
              onKeyDown={(e) => e.key === 'Escape' && setOpen(null)}
              onBlur={() => setOpen(null)}
            >
              {t.v}
            </button>
            {open === t.key + i && (
              <span role="tooltip" id={`term-${t.key.replace(/\W/g, '-')}-${i}`} className="term-pop">
                <strong>{t.v}</strong> {glossary[t.key]}
              </span>
            )}
          </span>
        );
    });
  return <span className={className}>{render(toks, '')}</span>;
}
