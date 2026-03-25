import os
from dotenv import load_dotenv

load_dotenv()

def upload_to_nfs(file_obj, remote_name):
    """
    Upload a file to the NFS share by writing directly to the
    locally mounted NFS directory (e.g. /mnt/nfs_compartido).
    The NFS share must already be mounted on the host machine.
    """
    nfs_mount_path = os.getenv('NFS_MOUNT_PATH', '/mnt/nfs_compartido')

    if not os.path.isdir(nfs_mount_path):
        raise Exception(
            f"NFS mount path '{nfs_mount_path}' does not exist. "
            "Make sure the NFS share is mounted on this machine."
        )

    dest = os.path.join(nfs_mount_path, remote_name)

    content = file_obj.read()
    if isinstance(content, str):
        content = content.encode()

    with open(dest, 'wb') as f:
        f.write(content)

    print(f"NFS Upload successful: {remote_name} -> {dest}")
