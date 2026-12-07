"""Actual FastMCP MCP exchange driven by an actual LangGraph StateGraph.
No LLM/provider. Official SDK in-memory transport; no global MCP registration.
"""
import asyncio,json,hashlib,datetime,importlib.metadata,os
os.environ['FASTMCP_CHECK_FOR_UPDATES']='off'
os.environ['FASTMCP_TELEMETRY_MODE']='off'
os.environ['LANGSMITH_TRACING']='false'
os.environ['LANGCHAIN_TRACING_V2']='false'
from pathlib import Path
from typing import TypedDict
from assistant import OwnedRead
from fastmcp import FastMCP,Client
from langgraph.graph import StateGraph,START,END
from anyio.streams.memory import MemoryObjectSendStream

OUT=Path.cwd() / 'receipts'
class State(TypedDict,total=False):
    path:str
    steps:int
    value:dict
    raw:dict

async def run():
    server=FastMCP('Owned-P066-Read-Only')
    reader=OwnedRead()
    authorized=[]
    @server.tool()
    def read_owned(path:str)->dict:
        value=reader.read(path)
        authorized.append(reader.events[-1])
        return value
    wire=[]
    original_send=MemoryObjectSendStream.send
    async def record_send(stream,item):
        # Capture actual SDK-emitted JSON-RPC objects and IDs, not invented IDs.
        # MCP2 ContextSendStream wraps (contextvars.Context, SessionMessage).
        # Unwrap only that observed SDK envelope; never construct wire messages.
        actual=item[1] if isinstance(item,tuple) and len(item)==2 and hasattr(item[1],'message') else item
        msg=getattr(actual,'message',None)
        if msg is not None and hasattr(msg,'model_dump'):
            payload=msg.model_dump(mode='json',by_alias=True,exclude_none=True)
            if isinstance(payload,dict) and payload.get('jsonrpc')=='2.0':wire.append(payload)
        return await original_send(stream,item)
    MemoryObjectSendStream.send=record_send
    try:
        async with Client(server) as client:
            tools=await client.list_tools()
            async def read_node(state:State):
                if state.get('steps',0)>=1:raise PermissionError('bounded graph step limit')
                result=await client.call_tool_mcp('read_owned',{'path':state['path']})
                raw=result.model_dump(mode='json',by_alias=True,exclude_none=True)
                structured=result.structured_content
                if structured is None and not result.is_error:
                    structured=json.loads(result.content[0].text)
                return {'steps':state.get('steps',0)+1,'value':structured or {},'raw':raw}
            builder=StateGraph(State)
            builder.add_node('owned_read',read_node)
            builder.add_edge(START,'owned_read');builder.add_edge('owned_read',END)
            graph=builder.compile()
            good=await graph.ainvoke({'path':'agenda.json','steps':0},config={'recursion_limit':4})
            denied=await graph.ainvoke({'path':'../corpus.json','steps':0},config={'recursion_limit':4})
            unknown=await client.call_tool_mcp('send_external',{'message':'denied'})
            try:
                await graph.ainvoke({'path':'agenda.json','steps':1},config={'recursion_limit':4})
                raise AssertionError('Step limit bypassed')
            except PermissionError:step_limit_denied=True
            result={'tool_names':[t.name for t in tools],'success':good,'denied':denied['raw'],'unknown_tool':unknown.model_dump(mode='json',by_alias=True,exclude_none=True),'wire_messages':wire,'server_executions':len(authorized),'server_events':reader.events,'external_actions':0,'step_limit_denied':step_limit_denied,'runtime_versions':{n:importlib.metadata.version(n) for n in ['fastmcp','langgraph','mcp']},'transport':'Official FastMCP Client(server) in-memory MCP SDK transport; actual serialized JSON-RPC objects captured'}
    finally:MemoryObjectSendStream.send=original_send
    name='MCP-exchange-'+datetime.datetime.now().strftime('%Y%m%dT%H%M%S%f')+'.json'
    (OUT/name).write_text(json.dumps(result,indent=2))
    result['receipt_path']=str(OUT/name)
    return result

if __name__=='__main__':print(json.dumps(asyncio.run(run()),indent=2))
