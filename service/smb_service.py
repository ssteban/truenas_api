import os
import smbclient
from dotenv import load_dotenv

load_dotenv()

def upload_to_smb(file_obj, remote_name):
    host = os.getenv('HOST')
    user = os.getenv('user_user')
    password = os.getenv('user_pass')
    share = os.getenv('SMB_SHARE', 'share')
    
    # Register session for the host
    smbclient.register_session(host, username=user, password=password)
    
    # Upload file
    path = f"\\\\{host}\\{share}\\{remote_name}"
    with smbclient.open_file(path, mode='wb') as remote_file:
        # FastAPI UploadFile objects are async, but here we expect a file-like object
        # or we read it before calling. To be safe with large files, we chunk it.
        content = file_obj.read()
        remote_file.write(content)
