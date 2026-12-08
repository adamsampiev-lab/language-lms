import { useCallback, useEffect, useState } from 'react';

/** Loads data from the backend and lets a page reload it after a change. */
export function useStore<T>(load: () => Promise<T>, initial: T): [T, () => void, boolean] {
  const [data, setData] = useState<T>(initial);
  const [ready, setReady] = useState(false);
  const [tick, setTick] = useState(0);
  useEffect(() => {
    let live = true;
    load().then((d) => {
      if (live) {
        setData(d);
        setReady(true);
      }
    });
    return () => {
      live = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tick]);
  const reload = useCallback(() => setTick((n) => n + 1), []);
  return [data, reload, ready];
}
