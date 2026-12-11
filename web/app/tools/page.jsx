import { Page } from '../../components/Chrome';
import ToolExplorer from '../../components/ToolExplorer';
import { CATALOG, CATS, CAT_TOTAL, TOTAL, N_READ, N_WRITE, N_RELAY } from '../../lib/site';

export const metadata = { title: 'Tools · Autheo MCP', description: `All ${TOTAL} Autheo MCP tools, searchable by domain and mode.`, alternates: { canonical: '/tools' } };

export default function Tools() {
  const cats = CATS.map((c) => ({ key: c.toLowerCase(), name: c, n: CAT_TOTAL[c] }));
  return (
    <Page page="tools.html">
      <div className="wrap">
        <div className="pagehead"><p className="eyebrow">The toolkit</p><h1>{TOTAL} tools, one connection.</h1>
          <p>{N_READ} read or simulate. {N_WRITE} opt-in tools change DevHub and {N_RELAY} relay a signed testnet transaction; every one of them previews before it acts.</p></div>
        <ToolExplorer tools={CATALOG} cats={cats} nWrite={N_WRITE + N_RELAY} />
      </div>
    </Page>
  );
}
