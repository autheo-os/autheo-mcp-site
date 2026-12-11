"""Generate/check public tool metadata without importing or running the MCP server."""
import argparse
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "web" / "data" / "catalog.json"
WRITE = {"autheo_devhub_deploy_git", "autheo_devhub_redeploy_project", "autheo_devhub_promote_deployment", "autheo_devhub_set_env_var", "autheo_devhub_delete_env_var", "autheo_devhub_attach_domain", "autheo_devhub_delete_project", "autheo_devhub_create_database", "autheo_devhub_delete_database", "autheo_devhub_rotate_database_credentials"}
LOCAL = {"autheo_get_server_info", "autheo_get_integration_guide", "autheo_marketplace_categories"}
CHAIN = {"autheo_get_network_status", "autheo_get_latest_block", "autheo_get_block", "autheo_get_transaction", "autheo_get_account", "autheo_get_balance"}
TESTNET = {"autheo_testnet_status", "autheo_testnet_balance", "autheo_testnet_evm_rpc", "autheo_testnet_cosmos_query", "autheo_testnet_explorer", "autheo_testnet_faucet_info", "autheo_testnet_send_raw_transaction", "autheo_testnet_broadcast_cosmos_tx"}
RELAY = {"autheo_testnet_send_raw_transaction", "autheo_testnet_broadcast_cosmos_tx"}
LEGACY = {"autheo_compute_search", "autheo_storage_search", "autheo_get_provider", "autheo_get_provider_reputation"}
OVERRIDES = {
    "autheo_get_provider": "Inspect a DevHub node by ID. This is not a Marketplace provider identity.",
    "autheo_get_provider_reputation": "Inspect DevHub node capacity metadata. Not a verified commercial reputation score.",
    "autheo_compute_quote": "Return a legacy compute simulation with unavailable pricing. No purchasable quote is available; use listing estimates instead.",
    "autheo_storage_quote": "Return a legacy storage simulation with unavailable pricing. No storage contract is created; use listing estimates instead.",
    "autheo_devhub_get_project": "Inspect settings for a deployment-backed DevHub project, not a complete inventory of all projects.",
    "autheo_devhub_get_job": "Inspect a DevHub build by its ID. This does not schedule a job.",
    "autheo_convert_theo_to_usd": "Convert THEO to a display-only USD estimate using a fresh configured price feed. No trade is executed.",
    "autheo_convert_usd_to_theo": "Convert a USD amount to a display-only THEO estimate using a fresh configured price feed. No trade is executed.",
}

def catalog(server):
    result = []
    for item in ast.walk(ast.parse(server.read_text())):
        if not isinstance(item, (ast.AsyncFunctionDef, ast.FunctionDef)):
            continue
        # `@mcp.tool(...)` for the read-only surface; `@app.tool(...)` for the opt-in write tools.
        if not any(isinstance(d, ast.Call) and isinstance(d.func, ast.Attribute) and isinstance(d.func.value, ast.Name) and d.func.value.id in {"mcp", "app"} and d.func.attr == "tool" for d in item.decorator_list):
            continue
        name = item.name
        if name in TESTNET:
            category, access = "Testnet", "Public Autheo testnet (chain id 21270). Fixed testnet endpoints, no credentials, nothing to configure."
        elif name in CHAIN:
            category, access = "Blockchain", "Configured CometBFT RPC or Cosmos REST endpoint. Network status also checks DevHub health."
        elif name.startswith("autheo_devhub_") or name in LEGACY:
            category, access = "DevHub", "Configured DevHub URL and Hive identity; scoped to the configured team."
        elif name.startswith("autheo_marketplace_") or name == "autheo_get_order":
            category, access = "Marketplace", "Configured Marketplace application URL. Public listing/capacity reads do not require a Clerk session."
            if "order" in name or "placement" in name or "settlement" in name or "provider_view" in name:
                access = "Configured Marketplace URL and a valid Clerk session. Upstream enforces buyer/provider role and tenant."
            if "l0_deployments" in name:
                access = "Private bridge URL and HMAC credentials; optional private CA and mTLS client certificates. Not public inventory."
        else:
            category, access = "Utilities", "Price conversions require a fresh configured Marketplace or explicit price feed. Unavailable prices are not fabricated."
        if name in LOCAL:
            access = "Local metadata only. No service endpoint or credentials required."
        if name.endswith("_quote"):
            access = "Legacy simulation only; returns unavailable pricing, never an authoritative checkout quote."
        if name in WRITE:
            access = "Opt-in: the server must start with AUTHEO_ENABLE_WRITES=1. Previews the request by default and sends it only with confirm=true. Needs DevHub credentials with write access."
        if name in RELAY:
            access = "Opt-in: the server must start with AUTHEO_ENABLE_WRITES=1. Relays a transaction that is already signed; the server holds no key. Checks the endpoint is the testnet, previews by default and sends only with confirm=true."
        if name == "autheo_testnet_faucet_info":
            access = "Local. Returns the faucet web address; the faucet form is not automated."
        mode = "Relay" if name in RELAY else "Write" if name in WRITE else "Local" if name in LOCAL else "Simulate" if "estimate_listing" in name or name.endswith("_quote") or "convert_" in name else "Read"
        args = item.args.args
        first_default = len(args) - len(item.args.defaults)
        inputs = [{"name": arg.arg, "type": ast.unparse(arg.annotation) if arg.annotation else "any", "required": i < first_default} for i, arg in enumerate(args)]
        description = OVERRIDES.get(name, " ".join((ast.get_docstring(item) or "").split()))
        result.append(dict(name=name, category=category, mode=mode, description=description, access=access, inputs=inputs))
    featured = [
        "autheo_marketplace_list_listings", "autheo_devhub_list_deployments",
        "autheo_get_latest_block", "autheo_marketplace_estimate_listing",
        "autheo_devhub_get_build_logs", "autheo_devhub_redeploy_project",
    ]
    result.sort(key=lambda tool: tool["name"])
    result.sort(key=lambda tool: featured.index(tool["name"]) if tool["name"] in featured else len(featured))
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Path to server.py in a separate Autheo MCP checkout")
    parser.add_argument("--check", action="store_true", help="Verify the committed catalog instead of updating it")
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error("--source must point to an existing Autheo MCP server.py")
    entries = catalog(args.source)
    data = json.dumps(entries, indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != data:
            raise SystemExit("Tool catalog is stale. Run python3 scripts/catalog.py --source /path/to/autheo-mcp/src/autheo_mcp/server.py")
        print(f"Catalog matches all {len(entries)} registered tools.")
    else:
        OUTPUT.write_bytes(data.encode("utf-8"))
        print(f"Generated {len(entries)} tool entries.")
