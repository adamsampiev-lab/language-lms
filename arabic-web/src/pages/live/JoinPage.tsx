import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useI18n } from '../../i18n';

export default function JoinPage() {
  const { t } = useI18n();
  const nav = useNavigate();
  const [code, setCode] = useState('');
  return (
    <div className="page narrow">
      <h1>{t('live.join.title')}</h1>
      <p className="lead">{t('live.join.text')}</p>
      <form className="join" onSubmit={(e) => { e.preventDefault(); if (code.trim()) nav(`/live/${code.trim().toUpperCase()}`); }}>
        <input value={code} onChange={(e) => setCode(e.target.value)} placeholder="KD4M7A" aria-label={t('live.code')} maxLength={8} autoCapitalize="characters" autoCorrect="off" spellCheck={false} />
        <button className="btn" type="submit">{t('live.join.btn')}</button>
      </form>
    </div>
  );
}
