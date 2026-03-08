import urllib.request
import ssl

url = "https://v.douyin.com/h3mOf7k0ZNA/"
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'})
try:
    res = urllib.request.urlopen(req, context=ctx)
    print("Resolved URL:", res.url)
except Exception as e:
    print("Error:", e)
    if hasattr(e, 'url'):
        print("Redirected URL:", e.url)
