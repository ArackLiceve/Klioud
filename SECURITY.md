# 安全配置说明

## 1. 生成安全Token
运行以下命令生成强随机Token:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## 2. 环境变量配置
创建 `.env` 文件在 server 目录:
```env
# 必填: 强认证Token (至少16字符)
AUTH_TOKEN=your_secure_token_here

# 可选配置
UPLOAD_DIR=./uploads
MAX_FILE_SIZE=104857600  # 100MB
ALLOWED_EXTENSIONS=txt,pdf,doc,docx,xls,xlsx,png,jpg,jpeg,gif,zip,rar
HOST=127.0.0.1  # 默认仅本地访问，公网部署设置为0.0.0.0
PORT=8001
```

## 3. 生产环境安全建议
✅ 使用HTTPS (推荐Caddy/Nginx反向代理)
✅ 配置防火墙限制访问IP
✅ 定期轮换认证Token
✅ 启用病毒扫描 (clamav)
✅ 配置定期备份
✅ 监控上传日志

## 4. 已实施的安全措施
- ✅ 路径遍历漏洞修复
- ✅ 文件类型白名单
- ✅ 随机文件名存储
- ✅ 速率限制 (10次/分钟)
- ✅ 安全文件权限
- ✅ 安全响应头
- ✅ 完整上传日志
- ✅ 强制强Token配置
- ✅ 默认本地绑定
- ✅ 锁定依赖版本