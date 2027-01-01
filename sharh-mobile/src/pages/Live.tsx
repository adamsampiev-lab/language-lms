// «Урок по коду» (profile) and «Начать занятие сейчас» (Home): a tutor starts a lesson, a student enters it.
import { useAccount } from '../backend';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { StudentLive, TutorLive } from '../components/LiveCode';
import { Crumbs, Shell } from '../components/shell';

export function Live() {
  const a = useA();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  const tutor = !!user && user.role !== 'student';
  const title = a(tutor ? 'startLesson' : 'codeLesson');
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [title]]} />
      <h1 className="display page-title">{title}</h1>
      {!ready ? <div className="loading" /> : tutor ? <TutorLive /> : <StudentLive />}
    </Shell>
  );
}
