// What waits for the signed-in person: homework given to a student, new works in a tutor's inbox.
// Every page shows the count (top bar) and needs the given homework (locks), so the answer is kept
// here and asked again at most once a minute, or right after something changed.
import { useEffect, useSyncExternalStore } from 'react';
import { backend, useAccount, type Assignment, type Submission } from './backend';
import { useMessages } from './running';

const FRESH = 60000;
interface Box<T> {
  value: T | null; // null = not known yet
  key: string;
  at: number;
}
function shared<T>(ask: (uid: string) => Promise<T>, none: T) {
  let box: Box<T> = { value: null, key: '', at: 0 };
  const subs = new Set<() => void>();
  const put = (b: Box<T>) => {
    box = b;
    subs.forEach((f) => f());
  };
  const load = (uid: string, force = false) => {
    if (!force && box.key === uid && Date.now() - box.at < FRESH) return;
    put({ value: box.key === uid ? box.value : null, key: uid, at: Date.now() });
    ask(uid).then(
      (value) => box.key === uid && put({ value, key: uid, at: Date.now() }),
      () => box.key === uid && box.value === null && put({ value: none, key: uid, at: 0 }),
    );
  };
  return {
    refresh: () => box.key && load(box.key, true),
    /** uid '' = nothing to ask for */
    use(uid: string): T | null {
      useEffect(() => {
        if (!uid) return;
        load(uid);
        const again = () => document.visibilityState === 'visible' && load(uid);
        document.addEventListener('visibilitychange', again);
        return () => document.removeEventListener('visibilitychange', again);
      }, [uid]);
      const b = useSyncExternalStore((f) => (subs.add(f), () => subs.delete(f)), () => box);
      return uid && b.key === uid ? b.value : null;
    },
  };
}
const tasks = shared<Assignment[]>((uid) => backend().then((b) => b.listAssignments(uid)), []);
const inbox = shared<number>(
  (uid) =>
    backend().then(async (b) => {
      // the admin also has the requests for a trial lesson
      const trials = b.isAdminUid(uid).then(async (yes) => (yes ? (await b.listTrials()).filter((x) => !x.done).length : 0));
      const [l, n] = await Promise.all([b.listSubmissions(true, true), trials.catch(() => 0)]);
      return l.length + n;
    }),
  0,
);

/** Homework given to the signed-in student (null while loading, and for guests and staff). */
export function useMyTasks() {
  const { user } = useAccount();
  return tasks.use(user?.role === 'student' ? user.uid : '');
}
/** New works in the tutor's inbox. */
export function useInboxCount() {
  const { user } = useAccount();
  return inbox.use(user && user.role !== 'student' ? user.uid : '') ?? 0;
}
export const refreshInbox = inbox.refresh;

// ---- the student's inbox: the tutor's invitations and checked homework ----
const SINCE = Date.UTC(2026, 11, 30); // the inbox appeared: works checked before that are not news
// every work the student sent: checked ones are the tutor's replies
const replies = shared<{ list: Submission[]; seen: number }>(
  () =>
    backend().then(async (b) => {
      const [l, seen] = await Promise.all([b.listSubmissions(false), b.inboxSeen().catch(() => 0)]);
      return { list: l, seen: Math.max(seen, SINCE) };
    }),
  { list: [], seen: SINCE },
);
export const refreshReplies = replies.refresh;
export function useStudentInbox() {
  const { user } = useAccount();
  const messages = useMessages();
  const r = replies.use(user?.role === 'student' ? user.uid : '');
  const unread = (messages ?? []).filter((m) => !m.readAt).length + (r?.list ?? []).filter((x) => x.status === 'checked' && (x.checkedAt ?? 0) > r!.seen).length;
  return { messages, replies: r?.list ?? null, seen: r?.seen ?? 0, unread };
}
