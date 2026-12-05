#!/usr/bin/env python3
"""Static generator for the Autheo MCP site (dependency-free).

    python _src/catalog.py --source /path/to/autheo-MCP/src/autheo_mcp/server.py   # refresh site/catalog.json
    python _src/build.py                                                            # write site/*.html

Every figure on the pages (counts in the landing graphic, tool cards, headline numbers) is computed
from site/catalog.json at build time.
"""
from __future__ import annotations

import html
import json
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
SRC = ROOT / "_src"
CATALOG = json.loads((SITE / "catalog.json").read_text(encoding="utf-8"))
REPO = "https://github.com/autheo-os/autheo-MCP"
SITE_URL = "https://autheo-mcp-site.shadw.app"
UPDATED = "2026-12-05"
E = html.escape

CATS = ["Blockchain", "Marketplace", "DevHub", "Utilities"]
reads = Counter(t["category"] for t in CATALOG if t["mode"] != "Write")
writes = [t for t in CATALOG if t["mode"] == "Write"]
TOTAL, N_READ, N_WRITE = len(CATALOG), len(CATALOG) - len(writes), len(writes)
RESOURCES = 5
WORD = {6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}

PAGES = [("index.html", "Home"), ("tools.html", "Tools"), ("deploy.html", "Deploy & change"), ("quickstart.html", "Quickstart")]

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M3 26 14 5h5l10 21h-7L16.5 14 11 26z" fill="currentColor"/>'
        '<path d="M14 23h5v5h-5z" fill="currentColor"/></svg>')


def head(title: str, desc: str, page: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#060b0c">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE_URL}/{'' if page == 'index.html' else page}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
<script src="app.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap topin">
<a class="brand" href="index.html" aria-label="Autheo MCP home">{LOGO}<span>autheo</span><small>MCP</small></a>
<nav class="nav" aria-label="Main">{''.join(f'<a href="{h}"{" aria-current=page" if h == page else ""}>{E(n)}</a>' for h, n in PAGES)}</nav>
<a class="gh" href="{REPO}">GitHub ↗</a>
</div></header>
<main id="main">
"""


def foot() -> str:
    return f"""</main>
<footer class="foot"><div class="wrap"><div class="footin">
<span>Autheo MCP · {TOTAL} tools · {RESOURCES} resources · checked {UPDATED}</span>
<span><a href="{REPO}">Source ↗</a> &nbsp; <a href="https://github.com/autheo-os/autheo-mcp-site">Website source ↗</a></span>
</div><div class="tree" aria-hidden="true"></div></div></footer>
</body>
</html>
"""


# ---------------------------------------------------------------- landing figure
def figure_desktop() -> str:
    """One composed figure: agent -> MCP -> the three domains, with the confirm gate on DevHub."""
    c = {k: reads[k] for k in CATS}
    tiles = [
        ("Blockchain", "#8e9bff", 22, f"{c['Blockchain']}", "read the chain", "tools.html#blockchain", ""),
        ("Marketplace", "#ffb84d", 154, f"{c['Marketplace']}", "browse listings", "tools.html#marketplace", ""),
        ("DevHub", "#00fed9", 286, f"{c['DevHub']}", f"inspect + {N_WRITE} that can change", "deploy.html", "gate"),
    ]
    out = ['<svg class="d" viewBox="0 0 1100 440" role="img" aria-labelledby="figt figd">',
           f'<title id="figt">Autheo MCP connects your assistant to the chain, the Marketplace and DevHub</title>',
           f'<desc id="figd">An assistant on the left calls Autheo MCP in the middle. It reaches {c["Blockchain"]} blockchain tools, '
           f'{c["Marketplace"]} Marketplace tools and {c["DevHub"]} DevHub read tools. {N_WRITE} DevHub tools can change things, and each one '
           f'previews first and needs confirm=true.</desc>']
    # connections
    for name, col, y, *_ in tiles:
        cy = y + 55
        quiet = "" if name == "DevHub" else " quiet"
        stroke = col if name == "DevHub" else ""
        sty = f' style="stroke:{stroke}"' if stroke else ""
        out.append(f'<path class="flow{quiet}"{sty} d="M520 220 C 600 220, 620 {cy}, 700 {cy}"/>')
    out.append('<path class="flow" style="stroke:#e8f1ee" d="M262 220 H 400"/>')
    # assistant
    out.append('<g><rect class="tile" x="40" y="176" width="222" height="88" rx="14" style="stroke:#27403f"/>'
               '<text x="64" y="212" font-size="13" class="mono dim" letter-spacing="1.5">YOUR AI</text>'
               '<text x="64" y="240" font-size="20" font-weight="700">Assistant</text></g>')
    # core
    out.append('<g><rect x="400" y="160" width="120" height="120" rx="24" fill="#0d1a1c" stroke="#00fed9" stroke-width="2"/>'
               '<path d="M436 252 458 196h10l22 56h-14l-13-36-13 36z" fill="#00fed9" transform="translate(4,0)"/>'
               '<text x="460" y="298" text-anchor="middle" font-size="15" font-weight="700">autheo MCP</text>'
               f'<text x="460" y="318" text-anchor="middle" font-size="13" class="mono dim">{TOTAL} tools</text></g>')
    # utilities chip under core
    out.append(f'<g><rect x="372" y="346" width="176" height="44" rx="22" fill="none" stroke="#b9c4bf" stroke-width="1.5" stroke-dasharray="4 4"/>'
               f'<text x="460" y="373" text-anchor="middle" font-size="14" fill="#b9c4bf" style="fill:#b9c4bf">+ {c["Utilities"]} helpers</text></g>')
    # tiles
    for name, col, y, n, sub, href, gate in tiles:
        out.append(f'<a href="{href}"><g><rect class="tile" x="700" y="{y}" width="360" height="110" rx="16" style="stroke:{col}"/>'
                   f'<text x="728" y="{y+38}" font-size="13" class="mono" letter-spacing="1.5" style="fill:{col}">{name.upper()}</text>'
                   f'<text x="728" y="{y+86}" font-size="48" font-weight="700" class="mono" style="fill:{col}">{n}</text>'
                   f'<text x="{728 + 28 * len(n) + 24}" y="{y+84}" font-size="16" class="dim">{E(sub)}</text></g></a>')
    # confirm gate on DevHub path
    out.append('<g><path d="M628 341 646 323 664 341 646 359z" fill="#ff6a5c"/>'
               '<text x="646" y="346" text-anchor="middle" font-size="13" font-weight="700" style="fill:#1a0603">!</text>'
               '<text x="646" y="384" text-anchor="middle" font-size="13" class="mono" style="fill:#ff6a5c">confirm=true</text></g>')
    # traced example
    out.append('<text x="40" y="420" font-size="13" class="mono dim">autheo_devhub_deploy_git  →  preview  →  confirm  →  build ready</text>')
    out.append('</svg>')
    return "".join(out)


def figure_mobile() -> str:
    c = {k: reads[k] for k in CATS}
    out = ['<svg class="m" viewBox="0 0 360 470" role="img" aria-label="Your assistant calls Autheo MCP, which reaches the chain, the Marketplace and DevHub; DevHub changes need a confirm.">']
    out.append('<path class="flow" style="stroke:#e8f1ee" d="M180 62 V 100"/>')
    for name, col, x in (("Blockchain", "#8e9bff", 10), ("Marketplace", "#ffb84d", 128), ("DevHub", "#00fed9", 246)):
        quiet = "" if name == "DevHub" else " quiet"
        sty = f' style="stroke:{col}"' if name == "DevHub" else ""
        out.append(f'<path class="flow{quiet}"{sty} d="M180 192 C 180 222, {x+52} 214, {x+52} 258"/>')
    out.append('<rect class="tile" x="90" y="8" width="180" height="54" rx="12" style="stroke:#27403f"/>'
               '<text x="180" y="30" text-anchor="middle" font-size="14" class="mono dim" letter-spacing="1.2">YOUR AI</text>'
               '<text x="180" y="52" text-anchor="middle" font-size="17" font-weight="700">Assistant</text>')
    out.append(f'<rect x="120" y="100" width="120" height="92" rx="20" fill="#0d1a1c" stroke="#00fed9" stroke-width="2"/>'
               '<text x="180" y="140" text-anchor="middle" font-size="16" font-weight="700">autheo MCP</text>'
               f'<text x="180" y="164" text-anchor="middle" font-size="14" class="mono dim">{TOTAL} tools</text>')
    for name, col, x, n, href in (("CHAIN", "#8e9bff", 10, c["Blockchain"], "tools.html#blockchain"),
                                  ("MARKET", "#ffb84d", 128, c["Marketplace"], "tools.html#marketplace"),
                                  ("DEVHUB", "#00fed9", 246, c["DevHub"], "deploy.html")):
        out.append(f'<a href="{href}"><rect class="tile" x="{x}" y="258" width="104" height="104" rx="14" style="stroke:{col}"/>'
                   f'<text x="{x+52}" y="286" text-anchor="middle" font-size="14" class="mono" style="fill:{col}" letter-spacing="1">{name}</text>'
                   f'<text x="{x+52}" y="336" text-anchor="middle" font-size="38" font-weight="700" class="mono" style="fill:{col}">{n}</text></a>')
    out.append(f'<path d="M298 376 314 360 330 376 314 392z" fill="#ff6a5c"/><text x="314" y="381" text-anchor="middle" font-size="14" font-weight="700" style="fill:#1a0603">!</text>'
               f'<text x="180" y="412" text-anchor="middle" font-size="14" class="mono" style="fill:#ff6a5c">{N_WRITE} can change · confirm=true</text>')
    out.append(f'<text x="180" y="446" text-anchor="middle" font-size="14" class="mono dim" style="fill:#b9c4bf">+ {c["Utilities"]} helpers</text>')
    out.append('</svg>')
    return "".join(out)


# ---------------------------------------------------------------- pages
def page_index() -> str:
    s = head("Autheo MCP: the network, in context", f"{TOTAL} tools that let your AI read Autheo's chain, Marketplace and DevHub, and deploy to DevHub when you opt in. Preview first, confirm to act.", "index.html")
    s += f"""<div class="wrap">
<section class="hero" aria-labelledby="h1">
<p class="eyebrow">The Autheo context layer</p>
<h1 id="h1">Your AI, wired into <em>Autheo.</em></h1>
<div class="herorow">
<p class="lede">Read the chain, browse the Marketplace and inspect DevHub. Opt in, and it deploys too: every change previews first and needs your confirm.</p>
<div class="cta"><a class="btn" href="quickstart.html">Start building</a><a class="btn ghost" href="tools.html">Explore {TOTAL} tools</a></div>
</div>
<div class="fig">{figure_desktop()}{figure_mobile()}</div>
<p class="figcap">Counts are read tools per domain, computed from the catalog. Orange is the confirm gate.</p>
</section>

<section class="section" aria-labelledby="dom">
<h2 id="dom">Three places it can reach.</h2>
<p class="lead">Each domain has its own page of tools, with what it needs to run.</p>
<div class="grid3">
<a class="dcard" data-c="blockchain" href="tools.html#blockchain"><span class="n">{reads['Blockchain']}</span><h3>The chain</h3><p>Blocks, transactions, accounts and THEO balances through CometBFT RPC and Cosmos REST.</p><span class="go">See chain tools →</span></a>
<a class="dcard" data-c="marketplace" href="tools.html#marketplace"><span class="n">{reads['Marketplace']}</span><h3>The Marketplace</h3><p>Listings, capacity, your orders, placement policies and settlement records. Estimates are local math, not quotes.</p><span class="go">See marketplace tools →</span></a>
<a class="dcard" data-c="devhub" href="deploy.html"><span class="n">{reads['DevHub'] + N_WRITE}</span><h3>DevHub</h3><p>Nodes, builds, logs, domains and functions to read. Deploy, redeploy, promote and set env vars when you opt in.</p><span class="go">See deploy &amp; change →</span></a>
</div>
</section>

<section class="section" aria-labelledby="how">
<h2 id="how">Look first. Then confirm.</h2>
<p class="lead">The {N_WRITE} tools that change DevHub are off until you start the server with <code>AUTHEO_ENABLE_WRITES=1</code>. Even then each call is a preview until you say so.</p>
<ol class="steps">
<li><b>1</b><h3>Preview</h3><p>Call the tool. It returns the exact request it would send, with secret values hidden, and sends nothing.</p></li>
<li><b>2</b><h3>Confirm</h3><p>Call it again with <code>confirm=true</code>. Only then does DevHub receive the change.</p></li>
<li><b>3</b><h3>Follow</h3><p>A deploy returns a build. <code>autheo_devhub_wait_for_build</code> and <code>autheo_devhub_get_build_logs</code> show it through.</p></li>
</ol>
<p style="margin-top:22px"><a class="btn ghost" href="deploy.html">What works today, tested against couchflare.com →</a></p>
</section>
</div>
"""
    return s + foot()


def tool_card(t: dict) -> str:
    cat = t["category"].lower()
    inputs = ", ".join(f"{i['name']} ({'required' if i['required'] else 'optional'})" for i in t["inputs"]) or "none"
    text = f"{t['name']} {t['description']} {t['category']} {t['mode']} {t['access']}".lower()
    mode_cls = "mode write" if t["mode"] == "Write" else "mode"
    return (f'<article class="tcard" data-c="{cat}" data-mode="{t["mode"].lower()}" data-text="{E(text)}">'
            f'<div class="meta"><span>{E(t["category"])}</span><span class="{mode_cls}">{E(t["mode"])}</span></div>'
            f'<h3>{E(t["name"])}</h3><p>{E(t["description"])}</p>'
            f'<details><summary>Access &amp; inputs</summary><p>{E(t["access"])}</p><p>Inputs: {E(inputs)}</p></details></article>')


def page_tools() -> str:
    s = head("Tools · Autheo MCP", f"All {TOTAL} Autheo MCP tools, searchable by domain and mode.", "tools.html")
    chips = ['<button class="chip" type="button" data-f="all" aria-pressed="true">All</button>']
    for cat in CATS:
        n = sum(1 for t in CATALOG if t["category"] == cat)
        chips.append(f'<button class="chip" type="button" data-f="{cat.lower()}" data-c="{cat.lower()}" aria-pressed="false"><i></i>{cat} {n}</button>')
    chips.append(f'<button class="chip" type="button" data-f="write" aria-pressed="false" style="--cc:var(--signal)"><i></i>Opt-in changes {N_WRITE}</button>')
    s += f"""<div class="wrap">
<div class="pagehead"><p class="eyebrow">The toolkit</p><h1>{TOTAL} tools, one connection.</h1>
<p>{N_READ} read or simulate. {N_WRITE} opt-in tools change DevHub, and every one of them previews before it acts.</p></div>
<div class="controls">
<div class="chips" role="group" aria-label="Filter tools">{''.join(chips)}</div>
<label class="search"><span class="sr-only">Search tools</span><input id="q" type="search" placeholder="Find a tool, e.g. build logs" autocomplete="off"></label>
</div>
<p class="count" id="count" role="status">{TOTAL} tools</p>
<div class="tgrid" id="tools">{''.join(tool_card(t) for t in CATALOG)}</div>
<p class="empty" id="empty" hidden>No tool matches. Clear the search or pick All.</p>
</div>
"""
    return s + foot()


def page_deploy() -> str:
    s = head("Deploy & change · Autheo MCP", "Deploy, redeploy, promote and configure DevHub projects from your AI, with a preview before every change. What has been tested against couchflare.com.", "deploy.html")
    names = {
        "autheo_devhub_deploy_git": "Deploy a public Git repository; leave the name empty for a random one",
        "autheo_devhub_redeploy_project": "Rebuild a project, with a fallback when the host's redeploy route fails",
        "autheo_devhub_promote_deployment": "Promote a deployment, or roll production back to an earlier one",
        "autheo_devhub_set_env_var": "Set an environment variable (the value is never echoed)",
        "autheo_devhub_delete_env_var": "Remove an environment variable",
        "autheo_devhub_attach_domain": "Attach a custom domain to a project",
        "autheo_devhub_delete_project": "Permanently delete a project; needs the project name repeated as confirm_name",
    }
    rows = [
        ("Health, overview, mesh, nodes", "ok", "Works", "Read with an API key. The mesh shows one node today."),
        ("Project settings and builds", "ok", "Works", "Read by project name; <code>wait_for_build</code> follows a build to ready."),
        ("Deploy a Git repository", "ok", "Works", "Deployed a public repo to a new project and followed the build to ready. A taken name gets a short suffix and a retry."),
        ("Redeploy a project", "ok", "Works", "The host's redeploy route answers 404, so the tool falls back to a git deploy with <code>redeploy=true</code>. Pass the project's <code>build_id</code>."),
        ("Write tools, preview", "ok", "Works", "A preview returns the request and sends nothing."),
        ("Delete a project", "ok", "Works", "Deleted a test project through the tool, with cascade cleanup reported complete."),
        ("Listing deployments and projects", "warn", "Workaround", "The hosted API refuses this for an API key. Set <code>AUTHEO_DEVHUB_PROJECTS</code> to your project names."),
        ("Chain writes", "soon", "Coming soon", "They arrive with the chain going live again in December 2026."),
    ]
    tr = "".join(f'<tr><th scope="row">{a}</th><td><span class="pill {k}">{p}</span></td><td>{n}</td></tr>' for a, k, p, n in rows)
    wl = "".join(f"<li><code>{n}</code>{E(names[n])}</li>" for n in names if n in {t["name"] for t in writes})
    s += f"""<div class="wrap">
<div class="pagehead"><p class="eyebrow">Deploy and change</p><h1>Look first. Then confirm.</h1>
<p>{WORD[N_WRITE].capitalize()} tools can change DevHub. They are off until you start the server with <code>AUTHEO_ENABLE_WRITES=1</code>, and each call is a preview until it carries <code>confirm=true</code>.</p></div>
<section class="section" style="padding-top:36px" aria-labelledby="flow">
<h2 id="flow">The flow</h2>
<ol class="steps">
<li><b>1</b><h3>Preview</h3><p>The tool returns the exact request it would send. Secret values show as hidden. Nothing is sent.</p></li>
<li><b>2</b><h3>Confirm</h3><p>Repeat the call with <code>confirm=true</code>. A deploy returns a build id and the project name.</p></li>
<li><b>3</b><h3>Follow</h3><p><code>autheo_devhub_wait_for_build</code> waits for ready, error or failed. <code>autheo_devhub_get_build_logs</code> shows the log.</p></li>
</ol>
<h3 style="margin-top:26px">An example</h3>
<pre><code>autheo_devhub_deploy_git {{ "repo_url": "https://github.com/you/site" }}
→ dry_run: true, would_send: POST /v1/git/deploy {{ repo_url, project: "calm-heron-3fa9" }}

autheo_devhub_deploy_git {{ "repo_url": "https://github.com/you/site", "confirm": true }}
→ build_id: "dpl-…", project: "calm-heron-3fa9"

autheo_devhub_wait_for_build {{ "build_id": "dpl-…" }}
→ state: "ready", alias: "calm-heron-3fa9.apps.autheo.com"</code></pre>
</section>
<section class="section" aria-labelledby="six">
<h2 id="six">The {WORD[N_WRITE]} tools</h2>
<ul class="wtools">{wl}</ul>
</section>
<section class="section" aria-labelledby="st">
<h2 id="st">Checked against DevHub at couchflare.com</h2>
<p class="lead">Updated {UPDATED}. This table changes as the MCP and the hosted DevHub change.</p>
<div class="status"><table><caption class="sr-only">What has been tested against the hosted DevHub</caption>
<thead><tr><th scope="col">Area</th><th scope="col">State</th><th scope="col">Note</th></tr></thead><tbody>{tr}</tbody></table></div>
</section>
</div>
"""
    return s + foot()


SETUPS = [
    ("macOS / Linux", """git clone https://github.com/autheo-os/autheo-MCP.git
cd autheo-MCP
python3 -m venv .venv
.venv/bin/python -m pip install -e .

# Local server; MCP clients launch this over stdio.
.venv/bin/python -m autheo_mcp.server""", "A quiet terminal is expected: this is a stdio MCP server, not a web server. Stop it with Ctrl+C before configuring your client."),
    ("Windows (PowerShell)", """git clone https://github.com/autheo-os/autheo-MCP.git
Set-Location autheo-MCP
py -3 -m venv .venv
.\\.venv\\Scripts\\python.exe -m pip install -e .

# Local server; MCP clients launch this over stdio.
.\\.venv\\Scripts\\python.exe -m autheo_mcp.server""", "Python 3.11+ is required. Calling the venv executable directly avoids activation-policy changes."),
    ("MCP client config (JSON)", json.dumps({"mcpServers": {"autheo": {
        "command": "/absolute/path/autheo-MCP/.venv/bin/python", "args": ["-m", "autheo_mcp.server"],
        "env": {"AUTHEO_PROFILE": "dev", "AUTHEO_DEVHUB_PROJECTS": "my-app",
                "AUTHEO_MARKETPLACE_API_URL": "https://marketplace.example.com",
                "AUTHEO_RPC_URL": "https://rpc.example.com", "AUTHEO_REST_URL": "https://rest.example.com"}}}}, indent=2),
     "Replace the example URLs and the path. On Windows use the absolute .venv\\Scripts\\python.exe path. Put AUTHEO_HIVE_API_KEY in your client's secure environment settings, and add AUTHEO_ENABLE_WRITES=1 only if you want the DevHub change tools."),
]
ENV = [
    ("AUTHEO_PROFILE", "<code>dev</code> points DevHub at the hosted couchflare.com; the default <code>local</code> uses 127.0.0.1:8786."),
    ("AUTHEO_HIVE_API_KEY", "A DevHub API key from Settings → API keys. Keep it in your client's secure environment, never in tool arguments."),
    ("AUTHEO_DEVHUB_PROJECTS", "Comma-separated project names, used for discovery when the host refuses to list deployments for an API key."),
    ("AUTHEO_ENABLE_WRITES", "Set to <code>1</code> to register the DevHub change tools. Off by default."),
    ("AUTHEO_MARKETPLACE_API_URL", "Marketplace origin. Unset by default; public listing reads need no session."),
    ("AUTHEO_RPC_URL / AUTHEO_REST_URL", "CometBFT RPC and Cosmos REST for chain reads."),
]
FAQ = [
    ("Is this a live Autheo dashboard?", "No. This site explains the MCP server. It never connects to your infrastructure or asks for credentials. Reads and changes happen in the server you run."),
    ("Can my AI deploy things?", f"To DevHub, yes, once you opt in with AUTHEO_ENABLE_WRITES=1. Each change previews first and needs confirm=true. Buying resources and chain transactions are not available; chain writes come with the chain."),
    ("Where do my credentials live?", "In your MCP server's environment, managed by you or your client's secure configuration. This site has no forms, analytics or backend calls."),
    ("Which AI clients work?", "Any client that runs local MCP servers over stdio. Config formats vary, so the JSON above is a common example; check your client's docs for where it goes."),
]


def page_quickstart() -> str:
    s = head("Quickstart · Autheo MCP", "Install Autheo MCP, set your environment and connect an AI client in a few minutes.", "quickstart.html")
    snips = "".join(f'<div class="snip"><h3>{E(label)}</h3><button class="copy" type="button" data-copy>Copy</button><pre><code>{E(code)}</code></pre><p class="note">{E(note)}</p></div>' for label, code, note in SETUPS)
    env = "".join(f"<tr><th scope=\"row\"><code>{E(k)}</code></th><td>{v}</td></tr>" for k, v in ENV)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    s += f"""<div class="wrap">
<div class="pagehead"><p class="eyebrow">Make the connection</p><h1>Run it locally in a few minutes.</h1>
<p>Python 3.11+, Git, and for DevHub an API key from your dashboard. The server speaks stdio, so your MCP client starts it.</p></div>
<section class="section" style="padding-top:36px"><div class="tabs">{snips}</div></section>
<section class="section" aria-labelledby="env"><h2 id="env">Environment</h2>
<p class="lead">All configuration comes from the server's environment. Nothing is read from tool arguments.</p>
<table class="envtable"><tbody>{env}</tbody></table></section>
<section class="section faq" aria-labelledby="faq"><h2 id="faq">Good to know</h2>{faq}</section>
</div>
"""
    return s + foot()


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><style>.f{fill:#0a7d6c}@media(prefers-color-scheme:dark){.f{fill:#00fed9}}</style>
<path class="f" d="M3 26 14 5h5l10 21h-7L16.5 14 11 26z"/><path class="f" d="M14 23h5v5h-5z"/></svg>
"""


def main() -> None:
    SITE.mkdir(exist_ok=True)
    pages = {"index.html": page_index(), "tools.html": page_tools(), "deploy.html": page_deploy(), "quickstart.html": page_quickstart()}
    for name, body in pages.items():
        (SITE / name).write_text(body, encoding="utf-8")
    shutil.copyfile(SRC / "style.css", SITE / "style.css")
    shutil.copyfile(SRC / "app.js", SITE / "app.js")
    (SITE / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if n == 'index.html' else n}</loc></url>" for n in pages)
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    print(f"built {len(pages)} pages, {TOTAL} tools ({N_READ} read, {N_WRITE} write) -> {SITE}")


if __name__ == "__main__":
    main()
