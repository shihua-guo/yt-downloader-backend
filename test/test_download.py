import urllib.request
import json

data = json.dumps({
    "url": "1.30 y@R.Pq 11/14 【街头健身】前水平神还原# 街头健身 # 极限运动 # 健身 https://v.douyin.com/iPU2BqfV/ 复制此链接，打开Dou音搜索"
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
