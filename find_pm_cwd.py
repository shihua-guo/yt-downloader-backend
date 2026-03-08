import subprocess
import json
import sys

try:
    cmd = ['ssh', '-o', 'StrictHostKeyChecking=no', 'root@192.168.2.200', 'pm2 jlist']
    output = subprocess.check_output(cmd)
    data = json.loads(output)
    for process in data:
        if process['name'] == 'yt-downloader-backend':
            print("FOUND_PWD:", process['pm2_env']['pm_cwd'])
            sys.exit(0)
    print("Process not found")
except Exception as e:
    print(f"Error: {e}")
