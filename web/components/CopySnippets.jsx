'use client';
import { useState } from 'react';

function Snip({ label, code, note }) {
  const [state, setState] = useState('Copy');
  const copy = () => {
    const done = (ok) => { setState(ok ? 'Copied' : 'Press Ctrl+C'); setTimeout(() => setState('Copy'), 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(code).then(() => done(true), () => done(false));
    else done(false);
  };
  return (
    <div className="snip">
      <h3>{label}</h3>
      <button className="copy" type="button" onClick={copy}>{state}</button>
      <pre><code>{code}</code></pre>
      <p className="note">{note}</p>
    </div>
  );
}

export default function CopySnippets({ setups }) {
  return <div className="tabs">{setups.map(([label, code, note]) => <Snip key={label} label={label} code={code} note={note} />)}</div>;
}
