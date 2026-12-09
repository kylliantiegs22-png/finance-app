/**
 * Ideas noted in the app and the GitHub issue they turn into. Pure functions so they can be tested.
 * An idea is saved on the phone; "Send to Claude" opens a ready-written issue on the project's GitHub page
 * (nothing is sent anywhere until the owner taps Create there). Each idea becomes one line:
 *   - [ ] (screen, date) text
 * scripts/feedback.mjs reads the same format back.
 */
export interface Idea {
  id: string;
  text: string;
  date: string; // YYYY-MM-DD
  ctx: string; // where the learner was, e.g. "Lesson 2.3 · Rule of 72 · screen 7 of 15"
  sent: boolean;
}

export const FEEDBACK_REPO = 'kylliantiegs22-png/finance-app';
export const MARKER = 'tally-feedback:v1';
export const MAX_IDEA_CHARS = 1000;
export const MAX_URL = 7000; // browsers and GitHub refuse very long links

const oneLine = (s: string) => s.replace(/\s+/g, ' ').trim();

/** "- [ ] (screen, date) text", with extra lines of a long note indented so they stay one idea. */
export function noteLine(i: Pick<Idea, 'text' | 'date' | 'ctx'>): string {
  const lines = i.text.trim().split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
  const [first = '', ...rest] = lines;
  return `- [ ] (${oneLine(i.ctx) || 'no screen'}, ${i.date}) ${first}${rest.map((l) => '\n  ' + l).join('')}`;
}

export function feedbackBody(ideas: Idea[], meta?: string): string {
  return `Feedback from the Tally app. <!-- ${MARKER} -->\n\n${ideas.map(noteLine).join('\n')}${meta ? '\n\n' + meta : ''}`;
}

export function feedbackTitle(ideas: Idea[]): string {
  const t = oneLine(ideas[0].text).slice(0, 60);
  return `Feedback: ${t}${ideas.length > 1 ? ` (+${ideas.length - 1} more)` : ''}`;
}

export function feedbackUrl(repo: string, title: string, body: string): string {
  return `https://github.com/${repo}/issues/new?labels=feedback&title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`;
}

export interface Fit {
  used: Idea[];
  url: string;
  cut: boolean;
}

/** As many ideas as fit in one link, oldest first. A single very long idea is shortened. */
export function fitFeedback(ideas: Idea[], repo: string, meta: string, maxLen = MAX_URL): Fit | null {
  for (let n = ideas.length; n > 0; n--) {
    const part = ideas.slice(0, n);
    const url = feedbackUrl(repo, feedbackTitle(part), feedbackBody(part, meta));
    if (url.length <= maxLen) return { used: part, url, cut: false };
  }
  if (!ideas.length) return null;
  let t = ideas[0].text;
  while (t.length > 20) {
    t = t.slice(0, Math.floor(t.length * 0.8));
    const one = [{ ...ideas[0], text: t + '…' }];
    const url = feedbackUrl(repo, feedbackTitle(one), feedbackBody(one, meta));
    if (url.length <= maxLen) return { used: [ideas[0]], url, cut: true };
  }
  return null;
}

/** The GitHub project this copy of the app belongs to: from a *.github.io address, else the default. */
export function feedbackRepo(hostname: string, pathname: string): string {
  const m = /^([^.]+)\.github\.io$/.exec(hostname);
  const seg = pathname.split('/')[1];
  return m && seg ? `${m[1]}/${seg}` : FEEDBACK_REPO;
}

export function appMeta(build: string, standalone: boolean, ua: string): string {
  const os = /iPhone|iPad/.test(ua) ? 'iPhone/iPad' : /Android/.test(ua) ? 'Android' : /Mac/.test(ua) ? 'Mac' : /Windows/.test(ua) ? 'Windows' : 'other';
  return `App: Tally ${build} · ${standalone ? 'installed app' : 'in the browser'} · ${os}`;
}

/** Where the learner was, from the route (and a hint from the open lesson, when there is one). */
export function ideaContext(route: string, hint: string | null): string {
  if (hint) return hint;
  const names: Record<string, string> = { '/': 'Learn', '/review': 'Review', '/progress': 'Progress', '/profile': 'Profile' };
  return names[route] ?? 'App';
}
