import { NAV, REPO, SITE_REPO, TOTAL, RESOURCES, UPDATED } from '../lib/site';

const Logo = () => (
  <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M3 26 14 5h5l10 21h-7L16.5 14 11 26z" fill="currentColor" /><path d="M14 23h5v5h-5z" fill="currentColor" /></svg>
);

export function Header({ page }) {
  return (
    <header className="top"><div className="wrap topin">
      <a className="brand" href="index.html" aria-label="Autheo MCP home"><Logo /><span>autheo</span><small>MCP</small></a>
      <nav className="nav" aria-label="Main">
        {NAV.map(([h, n]) => <a key={h} href={h} aria-current={h === page ? 'page' : undefined}>{n}</a>)}
      </nav>
      <a className="gh" href={REPO}>GitHub ↗</a>
    </div></header>
  );
}

export function Footer() {
  return (
    <footer className="foot"><div className="wrap"><div className="footin">
      <span>Autheo MCP · {TOTAL} tools · {RESOURCES} resources · checked {UPDATED}</span>
      <span><a href={REPO}>Source ↗</a> &nbsp; <a href={SITE_REPO}>Website source ↗</a></span>
    </div><div className="tree" aria-hidden="true" /></div></footer>
  );
}

export function Page({ page, children }) {
  return (<><Header page={page} /><main id="main">{children}</main><Footer /></>);
}
