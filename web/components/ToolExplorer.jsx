'use client';
import { useEffect, useMemo, useState } from 'react';

export default function ToolExplorer({ tools, cats, nWrite }) {
  const [filter, setFilter] = useState('all');
  const [q, setQ] = useState('');
  useEffect(() => {
    const h = decodeURIComponent((window.location.hash || '').slice(1)).toLowerCase();
    if (h && (cats.some((c) => c.key === h) || h === 'write')) setFilter(h);
  }, [cats]);
  const terms = q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const shown = useMemo(() => tools.filter((t) => {
    const okF = filter === 'all' || (filter === 'write' ? (t.mode === 'Write' || t.mode === 'Relay') : t.category.toLowerCase() === filter);
    const text = `${t.name} ${t.description} ${t.category} ${t.mode} ${t.access}`.toLowerCase();
    return okF && terms.every((w) => text.includes(w));
  }), [tools, filter, q]); // eslint-disable-line react-hooks/exhaustive-deps
  const chip = (key, label, extra = {}) => (
    <button key={key} className="chip" type="button" data-c={extra.c} style={extra.style} aria-pressed={filter === key} onClick={() => setFilter(key)}>
      {extra.dot ? <i /> : null}{label}
    </button>
  );
  return (
    <>
      <div className="controls">
        <div className="chips" role="group" aria-label="Filter tools">
          {chip('all', 'All')}
          {cats.map((c) => chip(c.key, `${c.name} ${c.n}`, { c: c.key, dot: true }))}
          {chip('write', `Opt-in changes ${nWrite}`, { dot: true, style: { '--cc': 'var(--signal)' } })}
        </div>
        <label className="search"><span className="sr-only">Search tools</span>
          <input id="q" type="search" placeholder="Find a tool, e.g. build logs" autoComplete="off" value={q} onChange={(e) => setQ(e.target.value)} />
        </label>
      </div>
      <p className="count" role="status">{shown.length} {shown.length === 1 ? 'tool' : 'tools'}</p>
      <div className="tgrid" id="tools">
        {tools.map((t) => {
          const on = shown.includes(t);
          const inputs = t.inputs.map((i) => `${i.name} (${i.required ? 'required' : 'optional'})`).join(', ') || 'none';
          return (
            <article key={t.name} className="tcard" data-c={t.category.toLowerCase()} data-mode={t.mode.toLowerCase()} hidden={!on}>
              <div className="meta"><span>{t.category}</span><span className={t.mode === 'Write' || t.mode === 'Relay' ? 'mode write' : 'mode'}>{t.mode}</span></div>
              <h3>{t.name}</h3><p>{t.description}</p>
              <details><summary>Access &amp; inputs</summary><p>{t.access}</p><p>Inputs: {inputs}</p></details>
            </article>
          );
        })}
      </div>
      {shown.length === 0 ? <p className="empty">No tool matches. Clear the search or pick All.</p> : null}
    </>
  );
}
