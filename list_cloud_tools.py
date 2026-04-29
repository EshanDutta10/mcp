import urllib.request
import json

url = 'https://mcp-fcc.fastmcp.app/mcp'
headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}

# 1. Initialize to get session ID
init_data = {
    'jsonrpc': '2.0',
    'id': '1',
    'method': 'initialize',
    'params': {
        'protocolVersion': '2024-11-05',
        'capabilities': {},
        'clientInfo': {'name': 'antigravity-searcher', 'version': '1.0'}
    }
}

try:
    req = urllib.request.Request(url, data=json.dumps(init_data).encode(), headers=headers)
    with urllib.request.urlopen(req) as response:
        res_headers = response.info()
        session_id = res_headers.get('mcp-session-id')
        print(f"Session ID: {session_id}")

    if session_id:
        call_headers = headers.copy()
        call_headers['mcp-session-id'] = session_id
        
        # 2. List tools
        list_tools_data = {
            'jsonrpc': '2.0',
            'id': '2',
            'method': 'tools/list',
            'params': {}
        }
        req = urllib.request.Request(url, data=json.dumps(list_tools_data).encode(), headers=call_headers)
        with urllib.request.urlopen(req) as response:
            tools_res = json.loads(response.read().decode())
            print("Tools available:")
            print(json.dumps(tools_res, indent=2))
except Exception as e:
    print(f"Error: {e}")
