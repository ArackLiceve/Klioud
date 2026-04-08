import os
from dotenv import load_dotenv
import secrets

# 加载环境变量
load_dotenv()

# 文件存储路径
UPLOAD_DIR = os.getenv('UPLOAD_DIR', './uploads')

# 认证token - 不提供默认值，强制用户配置
AUTH_TOKEN = os.getenv('AUTH_TOKEN')
if not AUTH_TOKEN:
    raise ValueError("AUTH_TOKEN must be set in environment variables. Do not use default values!")

# 最大文件大小（字节），默认100MB
MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE', '104857600'))

# 允许的文件扩展名白名单 - 禁止可执行/脚本文件
ALLOWED_EXTENSIONS = os.getenv('ALLOWED_EXTENSIONS', 'txt,pdf,doc,docx,xls,xlsx,png,jpg,jpeg,gif,zip,rar,7z,csv,json,xml,md').split(',')
ALLOWED_EXTENSIONS = [ext.strip().lower() for ext in ALLOWED_EXTENSIONS]

# 服务绑定地址 - 公网部署默认监听所有接口
HOST = os.getenv('HOST', '0.0.0.0')

# 服务端口
PORT = int(os.getenv('PORT', '8001'))

# 确保上传目录存在
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    # 设置目录权限 (仅所有者可读写执行)
    os.chmod(UPLOAD_DIR, 0o700)