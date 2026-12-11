import { Page } from '../components/Chrome';
import { Logo } from '../components/Logo';
import CopySnippets from '../components/CopySnippets';
import { figureDesktop, figureMobile } from '../lib/figure';
import { READS, TOTAL, N_WRITE, N_READ, N_CONFIRM, N_RELAY, TESTNET_TOOLS, TESTNET_BLURBS, RESOURCES, SETUPS } from '../lib/site';

export const metadata = { alternates: { canonical: '/' } };

export default function Home() {
  return (
    <Page page="index.html">
      <div className="wrap">
        <section className="hero" aria-labelledby="h1">
          <div className="mark" aria-hidden="true"><Logo /></div>
          <p className="eyebrow">The Autheo context layer</p>
          <h1 id="h1">Your AI, wired into <em>Autheo.</em></h1>
          <p className="lede">Read the chain, browse the Marketplace and inspect DevHub. Opt in, and it deploys too: every change previews first and needs your confirm.</p>
          <div className="cta"><a className="btn" href="quickstart.html">Start building</a><a className="btn ghost" href="tools.html">Explore {TOTAL} tools</a></div>
          <ul className="stats" aria-label="At a glance">
            <li><b>{TOTAL}</b><span>tools</span></li>
            <li><b>{N_READ}</b><span>read-only</span></li>
            <li><b>{N_CONFIRM}</b><span>need confirm</span></li>
            <li><b>{RESOURCES}</b><span>resources</span></li>
          </ul>
          <div className="fig" dangerouslySetInnerHTML={{ __html: figureDesktop() + figureMobile() }} />
          <p className="figcap">Counts are read tools per domain, computed from the catalog. Orange is the confirm gate.</p>
        </section>

        <section className="section center" aria-labelledby="dom">
          <h2 id="dom">Three places it can reach.</h2>
          <p className="lead">Each domain has its own page of tools, with what it needs to run.</p>
          <div className="grid3">
            <a className="dcard" data-c="blockchain" href="tools.html#blockchain"><span className="n">{READS.Blockchain}</span><h3>The chain</h3><p>Blocks, transactions, accounts and THEO balances through CometBFT RPC and Cosmos REST.</p><span className="go">See chain tools →</span></a>
            <a className="dcard" data-c="marketplace" href="tools.html#marketplace"><span className="n">{READS.Marketplace}</span><h3>The Marketplace</h3><p>Listings, capacity, your orders, placement policies and settlement records. Estimates are local math, not quotes.</p><span className="go">See marketplace tools →</span></a>
            <a className="dcard" data-c="devhub" href="deploy.html"><span className="n">{READS.DevHub + N_WRITE}</span><h3>DevHub</h3><p>Nodes, builds, logs, domains and functions to read. Deploy, redeploy, promote, set env vars and delete projects when you opt in.</p><span className="go">See deploy &amp; change →</span></a>
          </div>
          <div className="tnet" data-c="testnet">
            <h3>On the chain: the Autheo testnet</h3>
            <p>Chain id 21270, live today. {READS.Testnet} tools read it with no credentials. {N_RELAY} more are opt-in and only relay a transaction you signed elsewhere.</p>
            <ul className="wtools">{TESTNET_TOOLS.map((t) => <li key={t.name}><code>{t.name}</code>{TESTNET_BLURBS[t.name] || t.description}</li>)}</ul>
            <a className="go" href="tools.html#testnet">See the testnet tools →</a>
          </div>
        </section>

        <section className="section center" aria-labelledby="how">
          <h2 id="how">Look first. Then confirm.</h2>
          <p className="lead">The {N_WRITE} tools that change DevHub are off until you start the server with <code>AUTHEO_ENABLE_WRITES=1</code>. Even then each call is a preview until you say so.</p>
          <ol className="steps">
            <li><b>1</b><h3>Preview</h3><p>Call the tool. It returns the exact request it would send, with secret values hidden, and sends nothing.</p></li>
            <li><b>2</b><h3>Confirm</h3><p>Call it again with <code>confirm=true</code>. Only then does DevHub receive the change.</p></li>
            <li><b>3</b><h3>Follow</h3><p>A deploy returns a build. <code>autheo_devhub_wait_for_build</code> and <code>autheo_devhub_get_build_logs</code> show it through.</p></li>
          </ol>
          <p style={{ marginTop: 22 }}><a className="btn ghost" href="deploy.html">What works today, tested against couchflare.com →</a></p>
        </section>

        <section className="section center" aria-labelledby="go">
          <h2 id="go">Connect it in minutes.</h2>
          <p className="lead">Python 3.11+ and Git. Your MCP client starts the server over stdio, so there is nothing to host.</p>
          <div className="left"><CopySnippets setups={[SETUPS[0]]} /></div>
          <p style={{ marginTop: 22 }}><a className="btn" href="quickstart.html">Full quickstart, Windows and client config</a></p>
        </section>
      </div>
    </Page>
  );
}
