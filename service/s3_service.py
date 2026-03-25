import os
import boto3
from botocore.config import Config
from dotenv import load_dotenv

load_dotenv()

def upload_to_s3(file_obj, remote_name):
    endpoint_url = f"http://{os.getenv('HOST')}:{os.getenv('port_api')}"
    s3_user = os.getenv('s3_user')
    s3_pass = os.getenv('s3_pass')
    bucket = os.getenv('S3_BUCKET', 'bucket')
    
    s3 = boto3.client(
        's3',
        endpoint_url=endpoint_url,
        aws_access_key_id=s3_user,
        aws_secret_access_key=s3_pass,
        config=Config(signature_version='s3v4')
    )
    
    s3.upload_fileobj(file_obj, bucket, remote_name)
