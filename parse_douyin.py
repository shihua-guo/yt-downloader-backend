import json
import re

with open('test_note.html', 'r', encoding='utf-8') as f:
    text = f.read()

match = re.search(r'<script id="RENDER_DATA" type="application/json">(.*?)</script>', text)
if match:
    data_str = match.group(1)
    # decode uri component equivalent
    from urllib.parse import unquote
    data_str = unquote(data_str)
    
    try:
        data = json.loads(data_str)
        print("Successfully parsed RENDER_DATA.")
        # Try to find images
        
        # usually in something like data['app']['videoDetail']['images'] or similar
        # Let's just dump keys at the root
        print("Root keys:", data.keys())
        # Let's recursively search for "images" or "url_list"
        
        def find_images(obj, path=""):
            results = []
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if k == 'images' and isinstance(v, list):
                        results.append((path + "." + k, len(v)))
                    elif k == 'url_list' and isinstance(v, list):
                        results.append((path + "." + k, len(v)))
                    else:
                        results.extend(find_images(v, path + "." + k))
            elif isinstance(obj, list):
                for i, v in enumerate(obj):
                    results.extend(find_images(v, path + f"[{i}]"))
            return results
            
        print("Found:", find_images(data))
    except Exception as e:
        print("Parse error:", e)
else:
    print("No RENDER_DATA found.")
