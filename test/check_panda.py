import re

with open('test_panda.html', 'r', encoding='utf-8') as f:
    html = f.read()

# search for image links in dlpanda html
imgs = re.findall(r'<img[^>]+src="([^">]+)"', html)
print("Images found:", [img for img in imgs if 'douyin' in img or 'pstatp' in img or 'byteimg' in img])
