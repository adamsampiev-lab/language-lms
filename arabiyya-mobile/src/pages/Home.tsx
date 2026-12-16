// "Continue": one big button back to where the learner stopped, plus the current unit at a glance.
import { APP } from '../config';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, Icon, KIND_ICON } from '../components/ui';
import { KIND } from '../strings';

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <div className="loading" />;
  const last = prog.last;
  const unit = idx.units.find((u) => u.id === (last?.unit ?? 'b1u01')) ?? idx.units[0];
  const lesson = unit.lessons.find((l) => l.n === (last?.lesson ?? 1)) ?? unit.lessons[0];
  const doneCount = Object.keys(prog.done).length;
  const name = lang === 'ar' ? APP.nameAr : lang === 'ru' ? APP.nameRu : APP.name;
  return (
    <div className="home">
      <div className="brand">
        <div className="logo">ب</div>
        <div>
          <div className="brand-name">{name}</div>
          <div className="muted">
            {doneCount} {t('lessonsDone')}
          </div>
        </div>
      </div>

      <button
        className="resume"
        onClick={() => go(`/lesson/${unit.id}/${lesson.n}?s=${last?.step ?? 0}`)}
      >
        <div className="resume-top">
          <span className="muted-light">{last ? t('lastPlace') : t('startCourse')}</span>
          <span className="kind-chip">
            <Icon name={KIND_ICON[lesson.kind]} /> {KIND[lesson.kind][lang]}
          </span>
        </div>
        <div className="resume-unit">
          {t('book')} {unit.book} · {t('unit')} {unit.n}
        </div>
        <Ar big>{unit.title.ar ?? ''}</Ar>
        {lang !== 'ar' && <div className="resume-sub">{tx(unit.title)}</div>}
        <div className="resume-go">
          {t('lesson')} {lesson.n} <Icon name="play" />
        </div>
      </button>

      <h3 className="section-h">{t('unit')} {unit.n}</h3>
      <div className="lesson-strip">
        {unit.lessons.map((l) => {
          const done = prog.done[`${unit.id}/${l.n}`];
          return (
            <button key={l.n} className={`ls ${done ? 'done' : ''} ${l.n === lesson.n ? 'cur' : ''}`} onClick={() => go(`/lesson/${unit.id}/${l.n}`)}>
              <Icon name={done ? 'check' : KIND_ICON[l.kind]} />
              <span>{l.n}</span>
            </button>
          );
        })}
      </div>
      <button className="btn ghost wide" onClick={() => go(`/unit/${unit.id}`)}>
        {t('course')}
      </button>
    </div>
  );
}
