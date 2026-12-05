# Autheo MCP site

Static, multi-page site for [autheo-MCP](https://github.com/autheo-os/autheo-MCP). Live at https://autheo-mcp-site.shadw.app/.

- `web/` is the Next.js app (App Router, static export). `npm run build` in `web/` writes the export and copies it into `site/`.
- `site/` is the committed output that Shadw and Vercel serve as-is, no build step on the host. The repo root holds only static files (`index.html`, `vercel.json`, `fluid.json`).
- `_src/catalog.py` reads the MCP server's tool list into `web/data/catalog.json`; `_src/check.py` verifies deploy shape, links and counts.

```
python _src/catalog.py --source ../autheo-MCP/src/autheo_mcp/server.py
cd web && npm install && npm run build
python _src/check.py
```

Every count on the pages comes from `web/data/catalog.json`. Previous design: branch `legacy-2026-12-05`.
