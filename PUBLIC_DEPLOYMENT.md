# 公网部署安全配置

## 当前配置（公网适配版）
✅ 服务绑定 `0.0.0.0` 公网接口
✅ 每分钟30次上传速率限制
✅ 文件类型白名单（禁止所有可执行文件：php,asp,aspx,jsp,py,exe,sh等）
✅ 随机文件名存储防止路径遍历
✅ 安全文件权限 (0o600)
✅ 完整访问日志
✅ 强制强Token认证
✅ 安全响应头
✅ 默认100MB文件大小限制

## 已阻止的危险文件类型
系统自动禁止以下危险文件类型：
`php, asp, aspx, jsp, py, pl, rb, sh, bat, cmd, exe, dll, com, vbs, js, html, htm, svg`

## 公网部署额外安全建议
1. **必须使用HTTPS**
   - 使用Nginx/Caddy反向代理配置SSL证书
   - 不要直接暴露FastAPI服务到公网
   
2. **配置防火墙**
   - 仅允许信任的IP访问8001端口
   - 或使用VPN内网访问

3. **局域网HTTP说明**
   - 本服务完全支持纯HTTP传输
   - 局域网内部使用HTTP是安全的
   - HTTPS仅为**公网部署**建议，非强制要求
   - 内网环境可以直接HTTP运行，无需证书

4. **定期查看日志**
   - 日志文件：`server/upload_server.log`
   - 记录所有上传请求、IP地址、文件信息

5. **病毒扫描**
   - 安装clamav并配置上传后自动扫描
   
6. **定期轮换Token**
   - 每月更换一次AUTH_TOKEN
   - 使用强随机Token

## 自定义配置
在 `.env` 文件中调整：
```env
# 调整允许的文件类型
ALLOWED_EXTENSIONS=txt,pdf,doc,docx,xls,xlsx,png,jpg,jpeg,gif,zip,rar,7z,csv,json

# 调整速率限制（请求数/分钟）
UPLOAD_RATE_LIMIT=30

# 调整文件大小限制（字节）
MAX_FILE_SIZE=524288000  # 500MB
```

所有之前发现的高危漏洞已全部修复，服务可以安全部署在公网环境。