import { useEffect, useMemo, useState } from 'react';
import { t, type TKey } from '../i18n';
import {
  useStore, closeDialog, cleanupAnalyze, cleanupProgress, cleanupResult, setOnly, trashIds, openCompareIds, findDuplicates, toast,
  type SessionState,
} from '../store';
import type { CleanCat } from '../cleanup';
import { Dialog, Spinner } from './ui';
import { fmtBytes, fmtNum, thumbUrl } from '../util';
import { IconBroom, IconEye, IconTrash, IconLayers, IconCopy } from '../icons';

const CAT_ICON: Record<CleanCat | 'dupes', string> = {
  blurry: '🌫️', dark: '🌑', bright: '☀️', screenshots: '📱', similar: '👯', big: '🎞️', dupes: '📄',
};
type CardCat = CleanCat | 'dupes';
const ORDER: CardCat[] = ['blurry', 'similar', 'dupes', 'screenshots', 'dark', 'bright', 'big'];

/**
 * v2.1 Aufräumen: zeigt, was man meist nicht behalten will – unscharf, doppelt, sehr ähnlich, Bildschirmfotos,
 * zu dunkel/hell, große Videos. Nichts wird automatisch gelöscht; „In den Löschordner“ lässt sich rückgängig machen.
 */
export function CleanupDialog() {
  const s = useStore((st) => st.session);
  const [tick, setTick] = useState(0);
  const [confirm, setConfirm] = useState<CardCat | null>(null);
  const [dupesAsked, setDupesAsked] = useState(false);

  useEffect(() => {
    cleanupAnalyze();
    const iv = setInterval(() => setTick((x) => x + 1), 600);
    return () => clearInterval(iv);
  }, []);

  const prog = s ? cleanupProgress(s) : { done: 0, total: 0 };
  const running = prog.done < prog.total;
  // Während der Analyse alle ~1,2 s neu einteilen, danach nur bei Änderungen
  const key = s ? `${s.rev}:${running ? Math.floor(tick / 2) : 'x'}:${prog.done}` : '';
  const res = useMemo(() => (s ? cleanupResult(s) : null), [key]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!s || !res) return null;

  const idsOf = (c: CardCat): number[] => (c === 'dupes' ? [...s.dupes].filter((id) => !s.done.has(id)) : res.cats[c]);
  const sizeOf = (ids: number[]) => ids.reduce((a, id) => a + (s.byId.get(id)?.size || 0), 0);
  const total = ORDER.reduce((a, c) => a + idsOf(c).length, 0);
  const totalBytes = sizeOf([...new Set(ORDER.flatMap(idsOf))]);

  const show = (c: CardCat) => {
    const ids = c === 'similar' ? res.groups.flat() : idsOf(c);
    setOnly(ids, { grid: true });
    closeDialog();
  };
  const trash = (c: CardCat) => {
    const ids = idsOf(c);
    const r = trashIds(ids);
    setConfirm(null);
    if (r) toast('success', r.ids.length === 1 ? t('clean.trashed1') : t('clean.trashed', { n: fmtNum(r.ids.length) }), { timeout: 6000 });
  };

  return (
    <Dialog title={t('clean.title')} icon={<IconBroom size={20} />} size="wide" testId="cleanup" footer={
      <button className="btn primary" onClick={closeDialog}>{t('common.close')}</button>
    }>
      <p className="muted" style={{ marginTop: 0 }}>{t('clean.intro')}</p>
      {running ? (
        <div className="clean-progress" data-testid="clean-progress">
          <Spinner small />
          <span>{t('clean.analyzing', { n: fmtNum(prog.done), total: fmtNum(prog.total) })}</span>
          <div className="bar"><i style={{ width: `${prog.total ? (prog.done / prog.total) * 100 : 0}%` }} /></div>
        </div>
      ) : (
        <div className="clean-summary" data-testid="clean-summary">
          {total ? t('clean.found', { n: fmtNum(total), size: fmtBytes(totalBytes) }) : t('clean.nothing')}
        </div>
      )}
      <div className="clean-grid">
        {ORDER.map((c) => {
          const ids = idsOf(c);
          if (c === 'dupes' && !dupesAsked && !s.dupes.size) {
            return (
              <div key={c} className="clean-card" data-testid="clean-dupes">
                <div className="clean-emoji">{CAT_ICON[c]}</div>
                <div className="grow">
                  <div className="news-title">{t('clean.dupes')}</div>
                  <div className="news-text">{t('clean.dupes.desc')}</div>
                  <button className="btn sm" onClick={() => { setDupesAsked(true); findDuplicates(); }}>
                    <IconCopy size={14} /> {t('clean.dupes.search')}
                  </button>
                </div>
              </div>
            );
          }
          return (
            <div key={c} className={`clean-card${ids.length ? '' : ' empty'}`} data-testid={`clean-${c}`}>
              <div className="clean-emoji">{CAT_ICON[c]}</div>
              <div className="grow">
                <div className="news-title">
                  {t(`clean.${c}` as TKey)}
                  <span className="clean-count" data-testid={`clean-count-${c}`}>{fmtNum(ids.length)}</span>
                </div>
                <div className="news-text">
                  {t(`clean.${c}.desc` as TKey)}
                  {ids.length > 0 && <> · {fmtBytes(sizeOf(ids))}</>}
                </div>
                {ids.length > 0 && <Thumbs s={s} ids={c === 'similar' ? res.groups.slice(0, 3).flatMap((g) => g.slice(0, 2)) : ids} />}
                {ids.length > 0 && (
                  <div className="clean-actions">
                    <button className="btn sm" onClick={() => show(c)} data-testid={`clean-show-${c}`}>
                      <IconEye size={14} /> {t('clean.show')}
                    </button>
                    {c === 'similar' ? (
                      <button className="btn sm primary" onClick={() => { openCompareIds(res.groups[0]); closeDialog(); }} data-testid="clean-compare">
                        <IconLayers size={14} /> {t('clean.compare', { n: fmtNum(res.groups.length) })}
                      </button>
                    ) : confirm === c ? (
                      <button className="btn sm danger" onClick={() => trash(c)} data-testid={`clean-confirm-${c}`}>
                        <IconTrash size={14} /> {t('clean.sure', { n: fmtNum(ids.length) })}
                      </button>
                    ) : (
                      <button className="btn sm" onClick={() => setConfirm(c)} data-testid={`clean-trash-${c}`}>
                        <IconTrash size={14} /> {t('clean.trash')}
                      </button>
                    )}
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
      <p className="muted small" style={{ marginBottom: 0 }}>{t('clean.safe')}</p>
    </Dialog>
  );
}

function Thumbs({ s, ids }: { s: SessionState; ids: number[] }) {
  return (
    <div className="clean-thumbs">
      {ids.slice(0, 6).map((id) => {
        const it = s.byId.get(id);
        return it ? <img key={id} src={thumbUrl(it.path, 256)} alt="" loading="lazy" draggable={false} /> : null;
      })}
    </div>
  );
}
