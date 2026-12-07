import asyncio,json
from pathlib import Path
Path('receipts').mkdir(exist_ok=True)
from mcp_graph import run
r=asyncio.run(run())
assert r['server_executions']==1 and r['step_limit_denied']
print(json.dumps({'transport':r['transport'],'steps':r['success']['steps'],'denied':r['denied']['isError'],'versions':r['runtime_versions']}))
