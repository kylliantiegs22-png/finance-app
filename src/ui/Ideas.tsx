import { useCallback, useRef, useState } from 'react';
import { closeIdea, getIdeaHint, openIdea, useIdeaDialog } from '../lib/ideaUi';
import { setState, useApp } from '../lib/store';
import { dayKey } from '../logic/dates';
import { appMeta, feedbackBody, feedbackRepo, fitFeedback, ideaContext, MAX_IDEA_CHARS, type Idea } from '../logic/feedback';
import { useRoute } from '../router';
import { Button } from './bits';
import { Icon } from './Icon';
import { useModal } from './useModal';

const uid = () => Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-4);
const meta = () => appMeta(__BUILD_ID__, (window.matchMedia?.('(display-mode: standalone)').matches ?? false) || (navigator as { standalone?: boolean }).standalone === true, navigator.userAgent);
const shortDate = (d: string) => new Date(d + 'T12:00:00').toLocaleDateString('en-AU', { day: 'numeric', month: 'short' });

/** The lightbulb in the headers and lesson bar: note an improvement without leaving what you're doing. */
export function IdeaButton({ className = '' }: { className?: string }) {
  return (
    <button type="button" className={`idea-btn ${className}`} aria-label="Note an idea" aria-haspopup="dialog" data-testid="idea-open" onClick={() => openIdea(null)}>
      <Icon name="Lightbulb" size={22} weight="duotone" />
    </button>
  );
}

/** One note dialog for the whole app (mounted once in App), so it works inside a lesson too. */
export function IdeaSheet() {
  const dlg = useIdeaDialog();
  const route = useRoute();
  const ideas = useApp((s) => s.ideas);
  const ref = useRef<HTMLDivElement>(null);
  const [text, setText] = useState('');
  const [seen, setSeen] = useState<string | null>(null);
  const [ctx, setCtx] = useState('');
  const [err, setErr] = useState('');
  const close = useCallback(() => closeIdea(), []);
  useModal(ref, dlg.open, close);

  // Fill the form once each time the dialog opens (an existing idea to edit, or a blank one with its context).
  const key = dlg.open ? `open:${dlg.id ?? 'new'}` : null;
  if (key !== seen) {
    setSeen(key);
    if (dlg.open) {
      const existing = dlg.id ? ideas.find((i) => i.id === dlg.id) : undefined;
      setText(existing?.text ?? '');
      setCtx(existing ? existing.ctx || 'no screen' : ideaContext(route, getIdeaHint()));
      setErr('');
    }
  }
  if (!dlg.open) return null;

  const save = () => {
    const t = text.trim().slice(0, MAX_IDEA_CHARS);
    if (!t) {
      setErr('Write something first.');
      return;
    }
    const id = dlg.id;
    setState((s) => ({
      ...s,
      ideas: id
        ? s.ideas.map((i) => (i.id === id ? { ...i, text: t, sent: false } : i))
        : [{ id: uid(), text: t, date: dayKey(new Date()), ctx, sent: false }, ...s.ideas].slice(0, 200),
    }));
    close();
  };

  return (
    <div className="scrim idea-scrim" onClick={close}>
      <div ref={ref} className="sheet idea-sheet" role="dialog" aria-modal="true" aria-labelledby="idea-title" onClick={(e) => e.stopPropagation()} data-testid="idea-sheet">
        <h2 className="sheet-title" id="idea-title">
          <Icon name="Lightbulb" size={22} weight="duotone" /> {dlg.id ? 'Edit idea' : 'Note an idea'}
        </h2>
        <label className="field">
          <span className="field-label">What should change?</span>
          <textarea className="input idea-text" rows={4} maxLength={MAX_IDEA_CHARS} value={text} onChange={(e) => { setText(e.target.value); setErr(''); }} placeholder="A bug, something confusing, or something you'd like" data-testid="idea-text" />
        </label>
        <p className="muted small" data-testid="idea-ctx">
          Saved with: {ctx}
        </p>
        {err && (
          <p className="idea-err" role="alert">
            {err}
          </p>
        )}
        <div className="idea-actions">
          <Button variant="ghost" onClick={close}>
            Cancel
          </Button>
          <Button onClick={save} data-testid="idea-save">
            Save idea
          </Button>
        </div>
      </div>
    </div>
  );
}

/** Profile card: every idea waiting to go, and the ways to send them. */
export function IdeasCard() {
  const ideas = useApp((s) => s.ideas);
  const [pending, setPending] = useState<string[]>([]); // ideas in a link we just opened, awaiting "did it send?"
  const [msg, setMsg] = useState('');
  const todo = ideas.filter((i) => !i.sent);
  const sent = ideas.filter((i) => i.sent);
  const oldestFirst = () => todo.slice().reverse();
  const mark = (ids: string[], v: boolean) => setState((s) => ({ ...s, ideas: s.ideas.map((i) => (ids.includes(i.id) ? { ...i, sent: v } : i)) }));

  function send() {
    const fit = fitFeedback(oldestFirst(), feedbackRepo(location.hostname, location.pathname), meta());
    if (!fit) return setMsg('Nothing to send.');
    window.open(fit.url, '_blank', 'noopener');
    setPending(fit.used.map((i) => i.id));
    setMsg(fit.used.length < todo.length ? `Too long for one note: opened ${fit.used.length} of ${todo.length}. Send again for the rest.` : fit.cut ? 'One idea was shortened to fit.' : '');
  }
  async function copy() {
    try {
      await navigator.clipboard.writeText(feedbackBody(oldestFirst(), meta()));
      setMsg('Copied. Paste it into your chat with Claude.');
    } catch {
      setMsg('Could not copy on this device. Use Send to Claude instead.');
    }
  }
  const row = (i: Idea) => (
    <li key={i.id} className="idea-row" data-testid="idea-row">
      <p className="idea-row-text">{i.text}</p>
      <p className="muted small">
        {shortDate(i.date)}
        {i.ctx ? ` · ${i.ctx}` : ''}
        {i.sent ? ' · sent' : ''}
      </p>
      <div className="idea-row-actions">
        <button type="button" className="link-btn" onClick={() => openIdea(i.id)}>
          Edit
        </button>
        <button type="button" className="link-btn" onClick={() => setState((s) => ({ ...s, ideas: s.ideas.filter((x) => x.id !== i.id) }))}>
          Delete
        </button>
      </div>
    </li>
  );

  return (
    <section className="card" data-testid="ideas-card">
      <h2 className="h3">Ideas for Claude</h2>
      <p className="muted small">Note things to improve as you use the app. When you're ready, send them: they become one note on the project's GitHub page. It is public, so keep personal details out.</p>
      <Button variant="secondary" onClick={() => openIdea(null)}>
        <Icon name="Lightbulb" size={20} weight="duotone" /> New idea
      </Button>
      {todo.length === 0 ? <p className="muted small">Nothing waiting. Tap the lightbulb on any screen, even in a lesson.</p> : <ul className="idea-list">{todo.map(row)}</ul>}
      {todo.length > 0 && (
        <div className="idea-send">
          <Button onClick={send} data-testid="idea-send">
            <Icon name="ArrowRight" size={20} weight="bold" /> Send to Claude
          </Button>
          <Button variant="secondary" onClick={copy} data-testid="idea-copy">
            Copy
          </Button>
        </div>
      )}
      {pending.length > 0 && (
        <div className="idea-confirm" role="group" aria-label="Did it send?">
          <span>Did you create the note on GitHub?</span>
          <button type="button" className="link-btn" data-testid="idea-sent-yes" onClick={() => { mark(pending, true); setPending([]); setMsg('Marked as sent.'); }}>
            Yes, mark as sent
          </button>
          <button type="button" className="link-btn" onClick={() => setPending([])}>
            Not yet
          </button>
        </div>
      )}
      {msg && (
        <p className="muted small" role="status">
          {msg}
        </p>
      )}
      {sent.length > 0 && (
        <details className="idea-done">
          <summary>Sent ({sent.length})</summary>
          <ul className="idea-list">{sent.map(row)}</ul>
        </details>
      )}
    </section>
  );
}
