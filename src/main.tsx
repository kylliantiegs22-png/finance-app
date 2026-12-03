import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/inter/latin-400.css';
import '@fontsource/inter/latin-500.css';
import '@fontsource/inter/latin-600.css';
import '@fontsource/plus-jakarta-sans/latin-600.css';
import '@fontsource/plus-jakarta-sans/latin-700.css';
import '@fontsource/plus-jakarta-sans/latin-800.css';
import './styles/tokens.css';
import './styles/app.css';
import './styles/glass.css';
import { App } from './App';
import { ErrorBoundary } from './ui/ErrorBoundary';
import { deferredReload } from './lib/updates';
import { getState } from './lib/store';

document.documentElement.dataset.build = __BUILD_ID__;

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </StrictMode>,
);

if ('serviceWorker' in navigator && import.meta.env.PROD) {
  // A new version waits until it is safe (not mid-lesson, after onboarding), then takes over and the page reloads into it.
  let applyUpdate: (() => void) | null = null;
  const updater = deferredReload({ route: () => location.hash, onboarded: () => getState().onboarded, reload: () => applyUpdate?.() });
  window.addEventListener('hashchange', updater.check);
  document.addEventListener('visibilitychange', () => document.visibilityState === 'hidden' && updater.check());
  let registration: ServiceWorkerRegistration | undefined;
  let lastCheck = 0;
  // Installed phone apps are resumed, not reopened, so the browser's own check on navigation never happens: check on return.
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState !== 'visible' || !registration || Date.now() - lastCheck < 5 * 60_000) return;
    lastCheck = Date.now();
    registration.update().catch(() => undefined);
  });
  import('virtual:pwa-register').then(({ registerSW }) => {
    const update = registerSW({
      immediate: true,
      onNeedRefresh: () => updater.request(),
      onRegisteredSW: (_url, r) => {
        registration = r;
      },
    });
    applyUpdate = () => {
          void update(true);
          // Occasionally the browser keeps the new worker waiting even after it was told to take over; a reload
          // releases it. Only do this if the learner is still somewhere safe (never mid-lesson).
          window.setTimeout(() => {
            if (getState().onboarded && !location.hash.startsWith('#/play/')) location.reload();
          }, 3000);
        };
  });
}
