# Historical package documentation

Retained unchanged text below; its earlier publication status is historical, not current approval state.

# P066: AI Assistant with FastMCP and LangGraph

Actual installed FastMCP and LangGraph with official in-memory MCP transport; one bounded graph read, denied traversal, unknown tool and step limit. No LLM and no mock framework.

## Scope and origin
These are selected educational adapters from one shared source family, not independent intelligent engines. No model inference/training, account authentication, agents, network actions or uploads. Canonical original acceptance is retained, not enlarged by packaging. See PROVENANCE.json for original method and exact source hashes.

## Run locally
Use Python 3.14 from this directory, in fresh managed scratch and under the existing canonical LIGHT supervisor (timeout <=120 seconds, wait <=60 seconds):

```text
python -B -m unittest test_mcp -v
python -B example.py
```
Requires already-installed fastmcp==4.1.6, langgraph==1.2.20 and MCP SDK. Requirements files are retained exactly, not permission to install. If unavailable: HOLD; do not substitute a toy framework. Create receipts/ in owned scratch before tests. No global MCP registration.

## Rights and privacy
Existing MIT notice is preserved, not newly assigned. Per-file rights and reuse/account decisions remain pending. No owner calendars, inboxes, private records, credentials, receipts or browser profiles are bundled.
