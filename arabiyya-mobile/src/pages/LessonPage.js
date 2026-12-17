import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
// A lesson, in the Çay & Türkçe layout: breadcrumbs, title and tags, a strip of
// numbered step chips, the current step in a white panel, then "Mark done",
// "← Back" and "Next →" under it. Swipe left/right also moves between steps.
import { useEffect, useRef } from 'react';
import { loadIndex, loadUnit, useLoad } from '../content';
import { useI18n } from '../i18n';
import { markDone, markStep, useProgress, useSettings } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { Crumbs, Eyebrow, InstructionBox, Panel, Shell, Tag } from '../components/shell';
import { openBoard } from '../components/Board';
import { StepView } from '../steps/Steps';
import { stopAudio } from '../audio';
import { KIND, STEP } from '../strings';
export function LessonPage({ unit, n, step }) {
    const { t, tr, tx, lang } = useI18n();
    const { translation } = useSettings();
    const prog = useProgress();
    const content = useLoad(() => loadUnit(unit), [unit]);
    const idx = useLoad(loadIndex, []);
    const strip = useRef(null);
    const touch = useRef(null);
    const lesson = content?.lessons.find((l) => l.n === n);
    const total = lesson?.steps.length ?? 0;
    const finished = step >= total && total > 0;
    useEffect(() => {
        if (!lesson)
            return;
        if (step < total)
            markStep(unit, n, step);
        else
            markDone(unit, n);
        strip.current?.querySelector('.on')?.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' });
        return stopAudio;
    }, [unit, n, step, lesson, total]);
    if (!content || !idx)
        return _jsx(Shell, { children: null });
    if (!lesson)
        return _jsx(RedirectPages, { unit: unit, n: n });
    const to = (s) => {
        go(`/lesson/${unit}/${n}?s=${Math.max(0, Math.min(total, s))}`, true);
        document.querySelector('.lesson-strip')?.scrollIntoView({ block: 'start', behavior: 'smooth' });
    };
    const meta = idx.units.find((u) => u.id === unit);
    const nextLesson = meta.lessons.find((l) => l.n === n + 1);
    const cur = lesson.steps[Math.min(step, total - 1)];
    const seen = prog.steps[`${unit}/${n}`] ?? 0;
    const lessonDone = !!prog.done[`${unit}/${n}`];
    const boardScope = `${unit}/${n}`;
    const boardTitle = `${t('book')} ${meta.book} · ${t('unit')} ${meta.n} · ${t('lesson')} ${n}`;
    const rtl = lang === 'ar';
    const onTouchStart = (e) => {
        if (e.target.closest('canvas, .lesson-strip'))
            return;
        touch.current = { x: e.touches[0].clientX, y: e.touches[0].clientY };
    };
    const onTouchEnd = (e) => {
        if (!touch.current)
            return;
        const dx = e.changedTouches[0].clientX - touch.current.x;
        const dy = e.changedTouches[0].clientY - touch.current.y;
        touch.current = null;
        if (Math.abs(dx) < 70 || Math.abs(dy) > 50)
            return;
        const forward = rtl ? dx > 0 : dx < 0;
        to(step + (forward ? 1 : -1));
    };
    return (_jsxs(Shell, { children: [_jsx(Crumbs, { items: [
                    [t('home'), '/'],
                    [`${t('book')} ${meta.book} · ${t('unit')} ${meta.n}`, `/unit/${unit}`],
                    [`${t('lesson')} ${n}`],
                ] }), _jsx("h1", { className: "display page-title", children: tx(lesson.title) || KIND[lesson.kind][lang] }), _jsxs("div", { className: "tags", children: [_jsxs(Tag, { children: [_jsx(Icon, { name: KIND_ICON[lesson.kind] }), " ", KIND[lesson.kind][lang]] }), _jsxs(Tag, { children: [total, " ", t('steps')] }), lesson.mins && (_jsxs(Tag, { children: [_jsx(Icon, { name: "clock" }), " \u2248 ", lesson.mins, " ", t('min')] })), lessonDone && _jsxs(Tag, { children: ["\u2713 ", t('doneShort')] }), _jsxs("button", { className: "ctag tag-btn", onClick: () => openBoard(boardScope, boardTitle), children: [_jsx(Icon, { name: "board" }), " ", t('board')] })] }), _jsx("button", { className: "board-fab", onClick: () => openBoard(boardScope, boardTitle), "aria-label": t('board'), title: t('board'), children: _jsx(Icon, { name: "board" }) }), _jsxs("div", { className: "lesson-grid", children: [_jsx("div", { className: "lesson-strip", ref: strip, children: lesson.steps.map((s, i) => {
                            const on = i === step;
                            const ok = !on && (lessonDone || i < seen);
                            return (_jsxs("button", { className: `sc ${on ? 'on' : ''}`, onClick: () => to(i), children: [_jsx("span", { className: `sc-n ${on ? 'cur' : ok ? 'ok' : ''}`, children: ok ? _jsx(Icon, { name: "check" }) : i + 1 }), _jsx("span", { className: "sc-l", children: STEP[s.t]?.[lang] ?? s.t })] }, i));
                        }) }), _jsx("div", { onTouchStart: onTouchStart, onTouchEnd: onTouchEnd, children: finished ? (_jsxs(Panel, { className: "finish", children: [_jsx("div", { className: "finish-star", children: _jsx(Icon, { name: "star" }) }), _jsx("h2", { className: "display", children: t('lessonDone') }), _jsxs("div", { className: "btn-row center", children: [nextLesson && (_jsxs("button", { className: "btn", onClick: () => go(`/lesson/${unit}/${nextLesson.n}`), children: [t('nextLesson'), ": ", KIND[nextLesson.kind][lang], " ", _jsx(Icon, { name: "arrow" })] })), _jsxs("button", { className: "btn ghost", onClick: () => go(`/unit/${unit}`), children: [t('unit'), " ", meta.n] })] })] })) : (_jsxs(_Fragment, { children: [_jsxs(Panel, { className: "step-panel", children: [_jsxs(Eyebrow, { children: [STEP[cur.t]?.[lang] ?? cur.t, " \u00B7 ", step + 1, "/", total] }), cur.title.ar && _jsx(Ar, { className: "step-title", children: cur.title.ar }), translation && tr(cur.title) && _jsx("div", { className: "subtitle", children: tr(cur.title) }), cur.note && lang !== 'ar' && tr(cur.note) && _jsx(InstructionBox, { text: tr(cur.note) }), _jsx("div", { className: "step-body", children: _jsx(StepView, { step: cur, unit: unit, lesson: n }, `${unit}/${n}/${step}`) })] }), _jsxs("div", { className: "lesson-nav", children: [_jsx("span", { className: "spacer" }), step > 0 && (_jsxs("button", { className: "btn text", onClick: () => to(step - 1), children: [_jsx("span", { className: "flip", children: "\u2190" }), " ", t('back')] })), _jsxs("button", { className: "btn", onClick: () => to(step + 1), children: [step === total - 1 ? t('finish') : t('next'), " ", _jsx("span", { className: "flip", children: "\u2192" })] })] })] })) })] })] }));
}
function RedirectPages({ unit, n }) {
    useEffect(() => go(`/pages/${unit}/${n}`, true), [unit, n]);
    return null;
}
