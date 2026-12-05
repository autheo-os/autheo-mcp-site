import { Page } from '../../components/Chrome';
import CopySnippets from '../../components/CopySnippets';
import { SETUPS, ENV, FAQ } from '../../lib/site';

export const metadata = { title: 'Quickstart · Autheo MCP', description: 'Install Autheo MCP, set your environment and connect an AI client in a few minutes.', alternates: { canonical: '/quickstart' } };

export default function Quickstart() {
  return (
    <Page page="quickstart.html">
      <div className="wrap">
        <div className="pagehead"><p className="eyebrow">Make the connection</p><h1>Run it locally in a few minutes.</h1>
          <p>Python 3.11+, Git, and for DevHub an API key from your dashboard. The server speaks stdio, so your MCP client starts it.</p></div>
        <section className="section" style={{ paddingTop: 36 }}><CopySnippets setups={SETUPS} /></section>
        <section className="section" aria-labelledby="env"><h2 id="env">Environment</h2>
          <p className="lead">All configuration comes from the server&apos;s environment. Nothing is read from tool arguments.</p>
          <table className="envtable"><tbody>{ENV.map(([k, v]) => <tr key={k}><th scope="row"><code>{k}</code></th><td>{v}</td></tr>)}</tbody></table></section>
        <section className="section faq" aria-labelledby="faq"><h2 id="faq">Good to know</h2>
          {FAQ.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}</section>
      </div>
    </Page>
  );
}
