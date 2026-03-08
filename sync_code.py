import subprocess
import os
import tarfile

try:
    print("Creating tar on server...")
    subprocess.check_call(['ssh', '-o', 'StrictHostKeyChecking=no', 'root@192.168.2.200',
        "cd /root/clawd/projects/video-downloader && tar --exclude='node_modules' --exclude='.git' --exclude='downloads' --exclude='output' --exclude='public/videos' --exclude='*.mp4' --exclude='*.webm' --exclude='*.mkv' -czvf /root/yt-downloader-backend.tar.gz ."])

    print("Copying tar to local...")
    subprocess.check_call(['scp', '-o', 'StrictHostKeyChecking=no', 'root@192.168.2.200:/root/yt-downloader-backend.tar.gz', 'yt-downloader-backend.tar.gz'])

    print("Extracting tar locally...")
    os.makedirs('yt-downloader-backend', exist_ok=True)
    with tarfile.open('yt-downloader-backend.tar.gz', 'r:gz') as t:
        
        import os
        
        def is_within_directory(directory, target):
            
            abs_directory = os.path.abspath(directory)
            abs_target = os.path.abspath(target)
        
            prefix = os.path.commonprefix([abs_directory, abs_target])
            
            return prefix == abs_directory
        
        def safe_extract(tar, path=".", members=None, *, numeric_owner=False):
        
            for member in tar.getmembers():
                member_path = os.path.join(path, member.name)
                if not is_within_directory(path, member_path):
                    raise Exception("Attempted Path Traversal in Tar File")
        
            tar.extractall(path, members, numeric_owner=numeric_owner) 
            
        
        safe_extract(t, 'yt-downloader-backend')

    print("Done sync.")
except Exception as e:
    print(f"Error: {e}")
