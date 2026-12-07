# Retained CLI demonstration

Actual stdout from the verified frozen archive run, not invented output or a screenshot. This is a CLI/library project; no GUI is claimed. Machine-specific launcher paths are omitted.

## controls

Exit code: 0

```text
CAPABILITY_POLICY={"configured": true, "original_socket_has_ipv6": true, "effective_socket_has_ipv6": false, "scope": "isolated offline child only"}
CONTROL_SUMMARY={"mode": "controls", "configured_import_forbidden_attempts": [], "controls": [{"name": "2 127.0.0.1 bind", "event": "socket.bind", "denied_before_effect": true}, {"name": "2 127.0.0.1 connect", "event": "socket.connect", "denied_before_effect": true}, {"name": "2 192.0.2.1 bind", "event": "socket.bind", "denied_before_effect": true}, {"name": "2 192.0.2.1 connect", "event": "socket.connect", "denied_before_effect": true}, {"name": "23 ::1 bind", "event": "socket.bind", "denied_before_effect": true}, {"name": "23 ::1 connect", "event": "socket.connect", "denied_before_effect": true}, {"name": "23 2001:db8::1 bind", "event": "socket.bind", "denied_before_effect": true}, {"name": "23 2001:db8::1 connect", "event": "socket.connect", "denied_before_effect": true}, {"name": "DNS", "event": "socket.getaddrinfo", "denied_before_effect": true}, {"name": "child launch", "event": "subprocess.Popen", "denied_before_effect": true}, {"name": "shell launch", "event": "os.system", "denied_before_effect": true}], "all_denied_events": ["socket.bind", "socket.connect", "socket.bind", "socket.connect", "socket.bind", "socket.connect", "socket.bind", "socket.connect", "socket.getaddrinfo", "subprocess.Popen", "os.system"], "stdlib_wakeup_events": ["socket.bind", "socket.connect"], "pass": true}

```
## test

Exit code: 0

```text
CAPABILITY_POLICY={"configured": true, "original_socket_has_ipv6": true, "effective_socket_has_ipv6": false, "scope": "isolated offline child only"}
TEST_IDS=["test_mcp.SDKContract.test_real_fastmcp_langgraph_tool_exchange_and_denials"]
TEST_SUMMARY={"test_ids": ["test_mcp.SDKContract.test_real_fastmcp_langgraph_tool_exchange_and_denials"], "run": 1, "failures": 0, "errors": 0, "skips": 0, "forbidden_attempts": []}

```
## example

Exit code: 0

```text
CAPABILITY_POLICY={"configured": true, "original_socket_has_ipv6": true, "effective_socket_has_ipv6": false, "scope": "isolated offline child only"}
{"transport": "Official FastMCP Client(server) in-memory MCP SDK transport; actual serialized JSON-RPC objects captured", "steps": 1, "denied": true, "versions": {"fastmcp": "4.1.6", "langgraph": "1.2.20", "mcp": "2.3.0"}}
BOUNDARY={"forbidden_attempts": [], "network_or_subprocess_calls_allowed": 0}

```
