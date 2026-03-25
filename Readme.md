# Informe Final — TrueNAS File Upload API

Los **4 servicios** están verificados y funcionales ✅

## Resultados de las Pruebas

| Servicio | Endpoint | Resultado |
| :--- | :--- | :--- |
| **FTP** | `POST /upload/ftp` | ✅ [prueba.txt](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/archivos/prueba.txt) subido |
| **SMB** | `POST /upload/smb` | ✅ [prueba.txt](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/archivos/prueba.txt) subido |
| **S3** | `POST /upload/s3` | ✅ [prueba.txt](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/archivos/prueba.txt) subido |
| **NFS** | `POST /upload/nfs` | ✅ [prueba.txt](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/archivos/prueba.txt) subido y confirmado en `/mnt/nfs_compartido` |

---

## Cómo Funciona Cada Servicio

### 1. FTP — [ftp_service.py](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/service/ftp_service.py)

**¿Cómo se conecta?** Conexión FTP directa al servidor TrueNAS.

| Variable [.env](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/.env) | Descripción | Ejemplo |
| :--- | :--- | :--- |
| `HOST` | IP del servidor TrueNAS | `192.168.0.114` |
| `FTP_USER` | Usuario FTP | `ftp_user` |
| `FTP_PASS` | Contraseña FTP | `123456` |

**¿Dónde se guardan los archivos?**
En la carpeta raíz del usuario FTP configurado en TrueNAS (normalmente `/mnt/storage/ftp_data` o similar).

**Formato del archivo:** Se sube tal cual, con su nombre original. No se aplica ningún formato especial.

---

### 2. SMB — [smb_service.py](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/service/smb_service.py)

**¿Cómo se conecta?** Protocolo SMB (Windows Share) usando la librería `smbclient`.

| Variable [.env](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/.env) | Descripción | Ejemplo |
| :--- | :--- | :--- |
| `HOST` | IP del servidor TrueNAS | `192.168.0.114` |
| `user_user` | Usuario SMB | `test_user` |
| `user_pass` | Contraseña SMB | `123456` |
| `SMB_SHARE` | Nombre de la carpeta compartida | `smb_data` |

**¿Dónde se guardan los archivos?**
En la ruta de red `\\192.168.0.114\smb_data\nombre_archivo.txt`. Puedes acceder desde Windows escribiendo esa ruta en el explorador de archivos.

**Formato del archivo:** Se sube tal cual, con su nombre original.

---

### 3. S3 (MinIO) — [s3_service.py](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/service/s3_service.py)

**¿Cómo se conecta?** API S3 compatible (MinIO) usando `boto3`.

| Variable [.env](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/.env) | Descripción | Ejemplo |
| :--- | :--- | :--- |
| `HOST` | IP del servidor TrueNAS | `192.168.0.114` |
| `s3_user` | Access Key de MinIO | `minuser` |
| `s3_pass` | Secret Key de MinIO | `minuser123` |
| `port_api` | Puerto de la API S3 | `19000` |
| `S3_BUCKET` | Nombre del bucket | `data-storage` |

**¿Dónde se guardan los archivos?**
Dentro del bucket `data-storage` en MinIO. Puedes verlos en `http://192.168.0.114:19000` (consola web de MinIO).

**Formato del archivo:** Se sube como un "objeto" S3. El nombre del archivo se convierte en la "key" del objeto dentro del bucket.

---

### 4. NFS — [nfs_service.py](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/service/nfs_service.py)

**¿Cómo se conecta?** Escribe directamente en la carpeta NFS ya montada en el sistema, accesible desde Windows vía WSL.

| Variable [.env](file:///c:/Users/ssteb/Documents/proyects/trueNAS_api/.env) | Descripción | Ejemplo |
| :--- | :--- | :--- |
| `NFS_MOUNT_PATH` | Ruta local de la carpeta NFS montada | `\\wsl.localhost\Ubuntu\mnt\nfs_compartido` |

**¿Dónde se guardan los archivos?**
En `\\wsl.localhost\Ubuntu\mnt\nfs_compartido\nombre_archivo.txt`, que corresponde a `/mnt/nfs_compartido` dentro de Ubuntu WSL, que a su vez es el NFS export `/mnt/storage/nfs_data` del servidor TrueNAS.

**Formato del archivo:** Se sube tal cual, con su nombre original.

> [!IMPORTANT]
> Para que NFS funcione, el share debe estar montado previamente en Ubuntu WSL:
> ```bash
> sudo mount -t nfs -o vers=3 192.168.0.114:/mnt/storage/nfs_data /mnt/nfs_compartido
> ```

---

## Ejemplo de Uso (todos los endpoints)

```bash
# FTP
curl -X POST -F "file=@mi_archivo.txt" http://127.0.0.1:8000/upload/ftp

# SMB
curl -X POST -F "file=@mi_archivo.txt" http://127.0.0.1:8000/upload/smb

# S3
curl -X POST -F "file=@mi_archivo.txt" http://127.0.0.1:8000/upload/s3

# NFS
curl -X POST -F "file=@mi_archivo.txt" http://127.0.0.1:8000/upload/nfs
```

Todos los endpoints reciben un archivo vía `multipart/form-data` con el campo `file`. No requieren formato especial — se sube cualquier archivo tal como está.

## Estructura Final del Proyecto

```
trueNAS_api/
├── .env                    # Configuración de conexiones
├── main.py                 # FastAPI con los 4 endpoints
├── archivos/
│   └── prueba.txt          # Archivo de prueba
└── service/
    ├── ftp_service.py      # FTP directo a TrueNAS
    ├── smb_service.py      # SMB via smbclient
    ├── s3_service.py       # S3/MinIO via boto3
    └── nfs_service.py      # Escritura a carpeta NFS montada
```
