import { createContext, useContext } from 'react';

/** Which class is open, so a sub-section (homework) knows what it belongs to. */
export const ClassCtx = createContext<{ id: string; title: string } | null>(null);
export const useClassCtx = () => useContext(ClassCtx);
