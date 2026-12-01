import React from 'react';
import { motion } from 'framer-motion';
import { Camera, Map, History, Upload, ChevronRight } from 'lucide-react';
import { FarmerLanguageSelector } from './FarmerLanguageSelector';
import type { Language, OfflineQueueItem } from '../../types';
import type { TranslationDictionary } from './i18n';

interface FarmerHomeViewProps {
  t: TranslationDictionary;
  lang: Language;
  onLanguageChange: (lang: Language) => void;
  offlineQueue: OfflineQueueItem[];
  onSyncQueue: () => void;
  onRetryUncertain: () => void;
  uncertainScanCount: number;
  onScan: (e: React.ChangeEvent<HTMLInputElement>, type: 'leaf' | 'field') => void;
  onSelectSample?: (file: File) => void;
  onNavigateHistory: () => void;
}

export const FarmerHomeView: React.FC<FarmerHomeViewProps> = ({
  t,
  lang,
  onLanguageChange,
  offlineQueue,
  onSyncQueue,
  onRetryUncertain,
  uncertainScanCount,
  onScan,
  onNavigateHistory,
}) => {
  return (
    <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="farmer-home">
      <header className="farmer-home__header" lang={lang}>
        <h1>{t.welcome}</h1>
        <FarmerLanguageSelector lang={lang} onLanguageChange={onLanguageChange} />
      </header>

      <div className="farmer-home__actions" lang={lang}>
        {offlineQueue.length > 0 && (
          <div style={{ display: 'grid', gap: 8 }}>
            <button type="button" className="action-card" onClick={() => onSyncQueue()} style={{ width: '100%', textAlign: 'left', background: 'var(--accent-glow)', borderColor: 'var(--accent)', cursor: 'pointer' }}>
              <Upload size={32} color="var(--accent)" />
              <div>
                <div className="farmer-label" style={{ color: 'var(--accent)' }}>{t.syncScans} ({offlineQueue.length})</div>
                <div className="farmer-sublabel">{t.syncScansSub}</div>
              </div>
            </button>
            {uncertainScanCount > 0 && (
              <div role="status" style={{ border: '1px solid var(--warning)', borderRadius: 10, padding: 12, color: 'var(--text-primary)', background: 'var(--warning-glow)' }}>
                <p style={{ margin: '0 0 8px', lineHeight: 1.5 }}>
                  {uncertainScanCount} scan(s) have unknown delivery status. The server may already have processed them. They will not be sent again unless you explicitly retry.
                </p>
                <button type="button" onClick={onRetryUncertain}>
                  Explicitly retry uncertain scans
                </button>
              </div>
            )}
          </div>
        )}

        <label className="action-card farmer-action farmer-action--field file-control">
          <Map size={27} aria-hidden="true" />
          <span><strong>{t.scanField}</strong><small>{t.scanFieldSub}</small></span>
          <ChevronRight size={18} aria-hidden="true" />
          <input type="file" className="sr-only" accept="image/*" onChange={(e) => onScan(e, 'field')} />
        </label>

        <label className="action-card farmer-action file-control">
          <Camera size={27} aria-hidden="true" />
          <span><strong>{t.scanLeaf}</strong><small>{t.scanLeafSub}</small></span>
          <ChevronRight size={18} aria-hidden="true" />
          <input type="file" className="sr-only" accept="image/*" capture="environment" onChange={(e) => onScan(e, 'leaf')} />
        </label>

        <button type="button" className="action-card farmer-action" onClick={onNavigateHistory}>
          <History size={25} aria-hidden="true" />
          <span><strong>{t.pastScans}</strong><small>{t.pastScansSub}</small></span>
          <ChevronRight size={18} aria-hidden="true" />
        </button>
        <p className="farmer-home__tip">{t.tip}</p>
      </div>
    </motion.div>
  );
};
