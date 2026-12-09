// The small cast of the course (Layla, Karim, Anna, Daniel, ...), loaded once from content/cast.json.
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { useI18n } from '../i18n';
import { loadCast } from '../content';
import type { CastMember } from '../types';

const CastCtx = createContext<Record<string, CastMember>>({});

export function CastProvider({ children }: { children: ReactNode }) {
  const [cast, setCast] = useState<Record<string, CastMember>>({});
  useEffect(() => {
    loadCast().then(setCast).catch(() => undefined);
  }, []);
  return <CastCtx.Provider value={cast}>{children}</CastCtx.Provider>;
}

const COLORS = ['#2f5d7c', '#8a5a2b', '#5a7d4a', '#7a4a7d', '#b0603a', '#3b7d7a'];

export function useSpeakerName() {
  const cast = useContext(CastCtx);
  const { lang } = useI18n();
  return (id: string) => cast[id]?.name[lang] || cast[id]?.name.en || id;
}

export function Avatar({ id }: { id: string }) {
  const name = useSpeakerName()(id);
  const idx = [...id].reduce((s, c) => s + c.charCodeAt(0), 0) % COLORS.length;
  return (
    <span className="avatar" style={{ background: COLORS[idx] }} aria-hidden="true">
      {[...name][0]}
    </span>
  );
}
