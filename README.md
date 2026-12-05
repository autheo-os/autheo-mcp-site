# Autheo MCP site

Static, multi-page site for [autheo-MCP](https://github.com/autheo-os/autheo-MCP). Live at https://autheo-mcp-site.shadw.app/.

- `site/` is the committed output (deploys as-is on Vercel and Shadw, no build step on the host).
- `_src/` holds the generators: `catalog.py` reads the MCP server's tool list into `site/catalog.json`; `build.py` writes the pages; `check.py` verifies deploy shape, links and counts.

```
python _src/catalog.py --source ../autheo-MCP/src/autheo_mcp/server.py
python _src/build.py
python _src/check.py
```

Every count on the pages comes from `site/catalog.json`. Re-run the three commands when the MCP changes.
Previous design: branch `legacy-2026-12-05`.
