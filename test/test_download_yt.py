import urllib.request
import json

data = json.dumps({
    "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"
}).encode('utf-8')

req = urllib.request.Request('http://127.0.0.1:8003/api/download', data=data, headers={"Content-Type": "application/json"})

try:
    res = urllib.request.urlopen(req)
    print("Response status:", res.status)
    print("Response body:", res.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
except Exception as e:
    print(f"Error: {e}")
