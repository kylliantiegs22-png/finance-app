/** Which idea (if any) the note dialog is showing, and a hint about where the learner is (set by an open lesson). */
import { useSyncExternalStore } from 'react';

export type IdeaDialog = { open: false } | { open: true; id: string | null };
let dialog: IdeaDialog = { open: false };
let hint: string | null = null;
const listeners = new Set<() => void>();
const emit = () => listeners.forEach((l) => l());

export const openIdea = (id: string | null = null) => {
  dialog = { open: true, id };
  emit();
};
export const closeIdea = () => {
  dialog = { open: false };
  emit();
};
export const setIdeaHint = (h: string | null) => {
  hint = h;
};
export const getIdeaHint = () => hint;

export function useIdeaDialog(): IdeaDialog {
  return useSyncExternalStore(
    (cb) => {
      listeners.add(cb);
      return () => listeners.delete(cb);
    },
    () => dialog,
  );
}
