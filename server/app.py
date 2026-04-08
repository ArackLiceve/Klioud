from fastapi import FastAPI, UploadFile, File, HTTPException, Header, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import os
import uuid
import re
import logging
from datetime import datetime
from config import UPLOAD_DIR, AUTH_TOKEN, MAX_FILE_SIZE, ALLOWED_EXTENSIONS

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('upload_server.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = FastAPI()

# 配置速率限制
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS安全配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 安全头中间件
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response

# 验证token的依赖函数
def verify_token(authorization: str = Header(...), request: Request = None):
    client_ip = request.client.host if request and request.client else "unknown"
    if not authorization.startswith('Bearer '):
        logger.warning(f"Invalid authorization header format from {client_ip}")
        raise HTTPException(status_code=401, detail="Invalid authorization header format")
    token = authorization.split(' ')[1]
    if token != AUTH_TOKEN:
        logger.warning(f"Invalid token attempt from {client_ip}")
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return token

# 验证文件名和类型
def validate_file(file: UploadFile):
    # 提取安全的文件名
    filename = os.path.basename(file.filename)
    
    # 检查文件扩展名
    ext = os.path.splitext(filename)[1].lower().lstrip('.')
    if ext not in ALLOWED_EXTENSIONS:
        logger.warning(f"Rejected file type: {filename} (ext: {ext})")
        raise HTTPException(status_code=400, detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}")
    
    # 清理文件名 - 移除非安全字符
    filename = re.sub(r'[^\w\s\.\-]', '', filename)
    filename = filename.strip()
    
    if not filename:
        raise HTTPException(status_code=400, detail="Invalid filename")
    
    return filename

@app.post("/upload")
@limiter.limit("30/minute")  # 公网部署放宽到每分钟30次上传
async def upload_file(
    request: Request,
    file: UploadFile = File(...),
    token: str = Depends(verify_token)
):
    client_ip = request.client.host
    
    # 验证文件
    original_filename = validate_file(file)
    
    # 检查文件大小
    if MAX_FILE_SIZE > 0:
        # 读取文件内容以检查大小
        content = await file.read()
        if len(content) > MAX_FILE_SIZE:
            logger.warning(f"File too large from {client_ip}: {original_filename} ({len(content)} bytes)")
            raise HTTPException(status_code=413, detail=f"File size exceeds the limit of {MAX_FILE_SIZE} bytes")
        # 重置文件指针
        await file.seek(0)
    
    # 生成随机文件名避免覆盖和路径遍历
    file_ext = os.path.splitext(original_filename)[1]
    random_filename = f"{uuid.uuid4().hex}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, random_filename)
    
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # 设置安全的文件权限 (仅所有者可读写)
        os.chmod(file_path, 0o600)
        
        logger.info(f"File uploaded successfully from {client_ip}: {original_filename} -> {random_filename}")
        
        return JSONResponse(
            status_code=200,
            content={
                "message": "File uploaded successfully",
                "original_filename": original_filename,
                "stored_filename": random_filename,
                "file_size": len(content),
                "upload_time": datetime.now().isoformat()
            }
        )
    except Exception as e:
        logger.error(f"Error uploading file from {client_ip}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")

@app.get("/")
async def root():
    return {"message": "File upload server is running"}

if __name__ == "__main__":
    import uvicorn
    from config import HOST, PORT
    
    # 启动前安全检查
    if AUTH_TOKEN == 'default_token' or len(AUTH_TOKEN) < 16:
        logger.error("SECURITY WARNING: AUTH_TOKEN is too weak or using default value!")
        logger.error("Please set a strong random token (at least 16 characters)")
        logger.info("You can generate a secure token with: python -c \"import secrets; print(secrets.token_urlsafe(32))\"")
        exit(1)
    
    logger.info(f"Server starting on {HOST}:{PORT}")
    logger.info(f"Allowed file types: {ALLOWED_EXTENSIONS}")
    logger.info(f"Max file size: {MAX_FILE_SIZE / 1024 / 1024:.2f} MB")
    
    uvicorn.run(app, host=HOST, port=PORT)