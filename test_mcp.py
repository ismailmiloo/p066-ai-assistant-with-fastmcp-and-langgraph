import unittest,asyncio
class SDKContract(unittest.TestCase):
    def test_real_fastmcp_langgraph_tool_exchange_and_denials(self):
        import mcp_graph
        r=asyncio.run(mcp_graph.run())
        self.assertEqual(r['tool_names'],['read_owned'])
        self.assertEqual(r['success']['steps'],1)
        self.assertEqual(r['success']['value']['agenda'][0]['title'],'Synthetic project review')
        self.assertTrue(r['denied']['isError'])
        self.assertTrue(r['unknown_tool']['isError'])
        self.assertGreaterEqual(len(r['wire_messages']),6)
        self.assertTrue(any(x.get('method')=='tools/call' for x in r['wire_messages']))
        self.assertTrue(any('result' in x and 'id' in x for x in r['wire_messages']))
        self.assertEqual(r['server_executions'],1)
        self.assertEqual(r['external_actions'],0)

if __name__=='__main__':unittest.main(verbosity=2)
