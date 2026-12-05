import { Page } from '../../components/Chrome';
import { WRITES, N_WRITE, WORD, WRITE_BLURBS, STATUS_ROWS, DEPLOY_EXAMPLE, UPDATED } from '../../lib/site';

export const metadata = { title: 'Deploy & change · Autheo MCP', description: 'Deploy, redeploy, promote and configure DevHub projects from your AI, with a preview before every change. What has been tested against couchflare.com.', alternates: { canonical: '/deploy' } };

export default function Deploy() {
  const word = WORD[N_WRITE];
  const Cap = word[0].toUpperCase() + word.slice(1);
  return (
    <Page page="deploy.html">
      <div className="wrap">
        <div className="pagehead"><p className="eyebrow">Deploy and change</p><h1>Look first. Then confirm.</h1>
          <p>{Cap} tools can change DevHub. They are off until you start the server with <code>AUTHEO_ENABLE_WRITES=1</code>, and each call is a preview until it carries <code>confirm=true</code>.</p></div>
        <section className="section" style={{ paddingTop: 36 }} aria-labelledby="flow">
          <h2 id="flow">The flow</h2>
          <ol className="steps">
            <li><b>1</b><h3>Preview</h3><p>The tool returns the exact request it would send. Secret values show as hidden. Nothing is sent.</p></li>
            <li><b>2</b><h3>Confirm</h3><p>Repeat the call with <code>confirm=true</code>. A deploy returns a build id and the project name.</p></li>
            <li><b>3</b><h3>Follow</h3><p><code>autheo_devhub_wait_for_build</code> waits for ready, error or failed. <code>autheo_devhub_get_build_logs</code> shows the log.</p></li>
          </ol>
          <h3 style={{ marginTop: 26 }}>An example</h3>
          <pre><code>{DEPLOY_EXAMPLE}</code></pre>
        </section>
        <section className="section" aria-labelledby="six">
          <h2 id="six">The {word} tools</h2>
          <ul className="wtools">{WRITES.map((t) => <li key={t.name}><code>{t.name}</code>{WRITE_BLURBS[t.name] || t.description}</li>)}</ul>
        </section>
        <section className="section" aria-labelledby="st">
          <h2 id="st">Checked against DevHub at couchflare.com</h2>
          <p className="lead">Updated {UPDATED}. This table changes as the MCP and the hosted DevHub change.</p>
          <div className="status"><table><caption className="sr-only">What has been tested against the hosted DevHub</caption>
            <thead><tr><th scope="col">Area</th><th scope="col">State</th><th scope="col">Note</th></tr></thead>
            <tbody>{STATUS_ROWS.map(([a, k, p, n]) => <tr key={a}><th scope="row">{a}</th><td><span className={`pill ${k}`}>{p}</span></td><td>{n}</td></tr>)}</tbody></table></div>
        </section>
      </div>
    </Page>
  );
}
