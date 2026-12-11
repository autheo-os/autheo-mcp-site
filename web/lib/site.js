import catalog from '../data/catalog.json';

export const REPO = 'https://github.com/autheo-os/autheo-MCP';
export const SITE_REPO = 'https://github.com/autheo-os/autheo-mcp-site';
export const SITE_URL = 'https://autheo-mcp-site.shadw.app';
export const UPDATED = '2026-12-05';
export const RESOURCES = 5;
export const CATALOG = catalog;
export const CATS = ['Blockchain', 'Testnet', 'Marketplace', 'DevHub', 'Utilities'];
export const WORD = { 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten' };

export const WRITES = catalog.filter((t) => t.mode === 'Write');
export const TOTAL = catalog.length;
export const N_WRITE = WRITES.length;
export const RELAYS = catalog.filter((t) => t.mode === 'Relay');
export const N_RELAY = RELAYS.length;
export const N_CONFIRM = N_WRITE + N_RELAY;
export const N_READ = TOTAL - N_WRITE - N_RELAY;
export const READS = Object.fromEntries(CATS.map((c) => [c, catalog.filter((t) => t.category === c && t.mode !== 'Write' && t.mode !== 'Relay').length]));
export const CAT_TOTAL = Object.fromEntries(CATS.map((c) => [c, catalog.filter((t) => t.category === c).length]));

export const NAV = [['index.html', 'Home'], ['tools.html', 'Tools'], ['deploy.html', 'Deploy & change'], ['quickstart.html', 'Quickstart']];

export const TESTNET_TOOLS = catalog.filter((t) => t.category === 'Testnet');
export const TESTNET_BLURBS = {
  autheo_testnet_status: 'Live health: chain id 21270, blocks, gas, sync, app version, faucet',
  autheo_testnet_balance: 'THEO balance for a 0x or tautheo1 address',
  autheo_testnet_evm_rpc: 'Read-only EVM JSON-RPC: blocks, receipts, code, eth_call, logs',
  autheo_testnet_cosmos_query: 'Cosmos REST: validators, supply, governance, node info',
  autheo_testnet_explorer: 'Blockscout API: blocks, transactions, addresses, contracts',
  autheo_testnet_faucet_info: 'Where to get test THEO (a web form; not automated)',
  autheo_testnet_send_raw_transaction: 'Relay an EVM transaction you already signed (opt-in, confirm=true)',
  autheo_testnet_broadcast_cosmos_tx: 'Relay a signed Cosmos transaction (opt-in, confirm=true)',
};

export const WRITE_BLURBS = {
  autheo_devhub_deploy_git: 'Deploy a public Git repository; leave the name empty for a random one',
  autheo_devhub_redeploy_project: "Rebuild a project, with a fallback when the host's redeploy route fails",
  autheo_devhub_promote_deployment: 'Promote a deployment, or roll production back to an earlier one',
  autheo_devhub_set_env_var: 'Set an environment variable (the value is never echoed)',
  autheo_devhub_delete_env_var: 'Remove an environment variable',
  autheo_devhub_attach_domain: 'Attach a custom domain to a project',
  autheo_devhub_delete_project: 'Permanently delete a project; needs the project name repeated as confirm_name',
  autheo_devhub_create_database: 'Provision a Postgres, Redis or other database for a project; secrets are never returned',
  autheo_devhub_delete_database: 'Permanently delete a database; needs its name repeated as confirm_name',
  autheo_devhub_rotate_database_credentials: 'Rotate the credentials of a database; new values are never returned',
};

export const STATUS_ROWS = [
  ['Health, overview, mesh, nodes', 'ok', 'Works', 'Read with an API key. The mesh shows one node today.'],
  ['Project settings and builds', 'ok', 'Works', 'Read by project name; wait_for_build follows a build to ready.'],
  ['Deploy a Git repository', 'ok', 'Works', 'Deployed a public repo to a new project and followed the build to ready. A taken name gets a short suffix and a retry.'],
  ['Redeploy a project', 'ok', 'Works', "The host's redeploy route answers 404, so the tool deploys the remembered repository again with redeploy=true; no build_id is needed for projects deployed through the MCP."],
  ['Databases', 'ok', 'Works', 'Deployed DataDeck (Next.js with Postgres) and a Postgres database through the tool; health reported ready, live and attached. Secrets are never returned. The hosted DevHub does not serve engine metrics or the SQL console yet, Apps are served at <project>.couchflare.app.'],
  ['Write tools, preview', 'ok', 'Works', 'A preview returns the request and sends nothing.'],
  ['Delete a project', 'ok', 'Works', 'Deleted a test project through the tool, with cascade cleanup reported complete.'],
  ['Check a name, list projects, wait for a build', 'ok', 'Works', 'check_project_name and the project listing use the account list; a deploy with no name gets one derived from the repository, and wait=true returns the build state and url.'],
  ['Listing deployments', 'ok', 'Works', 'The hosted API refuses the deployments route for an API key, so the listing is built from the production deployment of each project in the gitops listing.'],
  ['Chain writes', 'soon', 'Coming soon', 'They arrive with the chain going live again in December 2026.'],
];

export const DEPLOY_EXAMPLE = `autheo_devhub_deploy_git { "repo_url": "https://github.com/you/site" }
→ dry_run: true, would_send: POST /v1/git/deploy { repo_url, project: "calm-heron-3fa9" }

autheo_devhub_deploy_git { "repo_url": "https://github.com/you/site", "confirm": true }
→ build_id: "dpl-…", project: "calm-heron-3fa9"

autheo_devhub_wait_for_build { "build_id": "dpl-…" }
→ state: "ready", url: "https://calm-heron-3fa9.couchflare.app"`;

export const SETUPS = [
  ['macOS / Linux', `git clone https://github.com/autheo-os/autheo-MCP.git
cd autheo-MCP
python3 -m venv .venv
.venv/bin/python -m pip install -e .

# Local server; MCP clients launch this over stdio.
.venv/bin/python -m autheo_mcp.server`, 'A quiet terminal is expected: this is a stdio MCP server, not a web server. Stop it with Ctrl+C before configuring your client.'],
  ['Windows (PowerShell)', String.raw`git clone https://github.com/autheo-os/autheo-MCP.git
Set-Location autheo-MCP
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .

# Local server; MCP clients launch this over stdio.
.\.venv\Scripts\python.exe -m autheo_mcp.server`, 'Python 3.11+ is required. Calling the venv executable directly avoids activation-policy changes.'],
  ['MCP client config (JSON)', JSON.stringify({ mcpServers: { autheo: {
    command: '/absolute/path/autheo-MCP/.venv/bin/python', args: ['-m', 'autheo_mcp.server'],
    env: { AUTHEO_PROFILE: 'dev', AUTHEO_DEVHUB_PROJECTS: 'my-app', AUTHEO_MARKETPLACE_API_URL: 'https://marketplace.example.com',
      AUTHEO_RPC_URL: 'https://rpc.example.com', AUTHEO_REST_URL: 'https://rest.example.com' } } } }, null, 2),
  "Replace the example URLs and the path. On Windows use the absolute .venv\\Scripts\\python.exe path. Put AUTHEO_HIVE_API_KEY in your client's secure environment settings, and add AUTHEO_ENABLE_WRITES=1 only if you want the DevHub change tools."],
];

export const ENV = [
  ['AUTHEO_PROFILE', 'dev points DevHub at the hosted couchflare.com (dashboard and API) and serves apps from <project>.couchflare.app; the default local uses 127.0.0.1:8786.'],
  ['AUTHEO_HIVE_API_KEY', "A DevHub API key from Settings → API keys. Keep it in your client's secure environment, never in tool arguments."],
  ['AUTHEO_DEVHUB_PROJECTS', 'Comma-separated project names, used for discovery when the host refuses to list deployments for an API key.'],
  ['AUTHEO_ENABLE_WRITES', 'Set to 1 to register the DevHub change tools. Off by default.'],
  ['AUTHEO_MARKETPLACE_API_URL', 'Marketplace origin. Unset by default; public listing reads need no session.'],
  ['AUTHEO_RPC_URL / AUTHEO_REST_URL', 'CometBFT RPC and Cosmos REST for chain reads.'],
];

export const FAQ = [
  ['Is this a live Autheo dashboard?', 'No. This site explains the MCP server. It never connects to your infrastructure or asks for credentials. Reads and changes happen in the server you run.'],
  ['Can my AI deploy things?', 'To DevHub, yes, once you opt in with AUTHEO_ENABLE_WRITES=1. Each change previews first and needs confirm=true. Buying resources and chain transactions are not available; chain writes come with the chain.'],
  ['Where do my credentials live?', "In your MCP server's environment, managed by you or your client's secure configuration. This site has no forms, analytics or backend calls."],
  ['Which AI clients work?', "Any client that runs local MCP servers over stdio. Config formats vary, so the JSON above is a common example; check your client's docs for where it goes."],
];
