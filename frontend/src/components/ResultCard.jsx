import React from 'react';
import { ShieldCheck, AlertTriangle } from 'lucide-react';

const ResultCard = ({ result }) => {
  if (!result) return null;

  const isFake = result.is_fake;

  return (
    <div className="card" style={{ marginTop: '2rem', border: isFake ? '2px solid #fee2e2' : '2px solid #d1fae5' }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '1rem' }}>
        <h2 style={{ fontSize: '1.25rem', margin: 0 }}>Analysis Result</h2>
        <div className={`result-badge ${isFake ? 'result-fake' : 'result-safe'}`}>
          {isFake ? <AlertTriangle size={16} style={{ marginRight: 6 }} /> : <ShieldCheck size={16} style={{ marginRight: 6 }} />}
          {isFake ? 'POTENTIALLY FAKE' : 'AUTHENTIC / REAL'}
        </div>
      </div>

      <div style={{ textAlign: 'left' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.9rem', color: '#64748b', marginBottom: '5px' }}>
          <span>Confidence Score</span>
          <span>{(result.confidence * 100).toFixed(1)}%</span>
        </div>

        <div style={{ height: '8px', background: '#e2e8f0', borderRadius: '4px', overflow: 'hidden' }}>
          <div
            style={{
              width: `${result.confidence * 100}%`,
              height: '100%',
              backgroundColor: isFake ? '#ef4444' : '#10b981',
              borderRadius: '4px',
              transition: 'width 1s ease-out'
            }}
          ></div>
        </div>

        <p style={{ marginTop: '1.5rem', fontFamily: 'JetBrains Mono', fontSize: '0.9rem', color: '#475569' }}>
          <strong>Reasoning:</strong> {result.reason}
        </p>
      </div>
    </div>
  );
};

export default ResultCard;
