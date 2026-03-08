module.exports = {
  apps: [
    {
      name: 'yt-downloader-backend',
      cwd: '/root/clawd/projects/video-downloader',
      script: '/root/clawd/projects/video-downloader/venv/bin/python',
      args: '-m uvicorn app:app --host 127.0.0.1 --port 8003',
      interpreter: 'none',
      autorestart: true,
      max_restarts: 10,
      restart_delay: 2000,
      env: {
        PYTHONUNBUFFERED: '1'
      },
      error_file: '/root/.pm2/logs/yt-downloader-backend-error.log',
      out_file: '/root/.pm2/logs/yt-downloader-backend-out.log',
      time: true
    }
  ]
};
