from ftplib import FTP
import os
from dotenv import load_dotenv

load_dotenv()

def upload_to_ftp(file_obj, remote_name):
    ftp = FTP(os.getenv('HOST'))
    ftp.login(user=os.getenv('FTP_USER'), passwd=os.getenv('FTP_PASS'))
    ftp.storbinary(f'STOR {remote_name}', file_obj)
    ftp.quit()