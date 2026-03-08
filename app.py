from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import subprocess
import re
from pathlib import Path
from urllib.parse import quote

APP_ROOT = Path('/root/clawd/projects/video-downloader')
DOWNLOAD_DIR = Path('/mnt/data/4T/internet_video')
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title='YouTube Downloader API')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

class DownloadReq(BaseModel):
    url: str
    mode: str = 'mp4'  # mp4 | mp3


@app.get('/health')
def health():
    return {'ok': True}


@app.get('/api/files')
def list_files():
    files = []
    for p in sorted(DOWNLOAD_DIR.iterdir(), key=lambda x: x.stat().st_mtime, reverse=True):
        if p.is_file() and not p.name.startswith('.') and p.name != 'index.html':
            files.append({
                'name': p.name,
                'size': p.stat().st_size,
                'mtime': int(p.stat().st_mtime),
                'url': f"/internet_video/{quote(p.name)}"
            })
    return {'files': files}


@app.post('/api/download')
def download(req: DownloadReq):
    url_text = req.url.strip()
    if not url_text:
        raise HTTPException(status_code=400, detail='url is required')

    # Extract HTTP/HTTPS URL from input text (useful for Douyin share texts)
    match = re.search(r'https?://[^\s]+', url_text)
    if not match:
        raise HTTPException(status_code=400, detail='no valid url found in input')
        
    url = match.group(0)

    # Resolve short links to check for /note/
    import urllib.request
    resolved_url = url
    try:
        url_req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        )
        res = urllib.request.urlopen(url_req, timeout=5)
        resolved_url = res.url
    except Exception as e:
        pass # ignore if it fails, fallback to original

    # Reject Douyin Note (图文) links friendly
    if '.douyin.com/note/' in resolved_url:
        raise HTTPException(status_code=400, detail='当前暂不支持下载抖音图文内容')

    ytdlp = '/root/clawd/projects/video-downloader/venv/bin/yt-dlp'
    if req.mode == 'mp3':
        cmd = [
            ytdlp,
            '-x', '--audio-format', 'mp3',
            '--restrict-filenames',
            '-o', str(DOWNLOAD_DIR / '%(title)s-%(id)s.%(ext)s'),
            url,
        ]
    else:
        cmd = [
            ytdlp,
            '-f', 'bv*+ba/b',
            '--merge-output-format', 'mp4',
            '--restrict-filenames',
            '-o', str(DOWNLOAD_DIR / '%(title)s-%(id)s.%(ext)s'),
            url,
        ]

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=1200)
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail='download timeout')

    if proc.returncode != 0:
        msg = (proc.stderr or proc.stdout or 'yt-dlp failed').strip()
        raise HTTPException(status_code=500, detail=msg[-2000:])

    return JSONResponse({'ok': True, 'message': 'download completed'})
