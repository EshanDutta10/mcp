import urllib.request
import json

url = 'http://localhost:8000/mcp'
headers = {'Content-Type': 'application/json', 'Accept': 'application/json'}

# Create a session
data = {
    'jsonrpc': '2.0',
    'id': '1',
    'method': 'initialize',
    'params': {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'tester', 'version': '1.0'}}
}
req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers)
with urllib.request.urlopen(req) as response:
    res_headers = response.info()
    session_id = res_headers.get('mcp-session-id')

if session_id:
    call_headers = headers.copy()
    call_headers['mcp-session-id'] = session_id
    
    # Call multiply_multiply_post
    tool_data = {
        'jsonrpc': '2.0',
        'id': '4',
        'method': 'tools/call',
        'params': {'name': 'multiply_multiply_post', 'arguments': {'a': 12, 'b': 9}}
    }
    req = urllib.request.Request(url, data=json.dumps(tool_data).encode(), headers=call_headers)
    with urllib.request.urlopen(req) as response:
        print(f"Tool Result: {response.read().decode()}")
