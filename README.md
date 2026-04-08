# Klioud - CLI 云端文件存储工具

## 项目概述

Klioud 是一个轻量级命令行云端文件存储工具，包含服务端API和C语言客户端两部分。目前已支持安全文件上传，未来将扩展为完整的CLI云存储解决方案，支持文件上传、下载、查询、管理等完整功能。

## 技术栈

### 服务端
- Python 3.8+
- FastAPI 框架
- Uvicorn ASGI服务器
- python-multipart（处理文件上传）
- python-dotenv（管理环境变量）

### 客户端
- C语言
- 系统curl命令

## 项目结构

```
├── server/                 # 服务端代码
│   ├── app.py              # 主应用文件
│   ├── config.py           # 配置文件
│   ├── requirements.txt    # 依赖文件
│   ├── .env                # 环境变量配置
│   └── .env.example        # 环境变量示例
├── client/                 # 客户端代码
│   ├── uploader.c          # 客户端主文件
│   ├── Makefile            # 编译配置
│   └── README.md           # 客户端使用说明
└── README.md               # 项目整体说明
```

## 快速开始

### 服务端

1. 安装依赖

```bash
# 在server目录下执行
pip install -r requirements.txt
```

2. 配置环境变量

复制 `.env.example` 文件为 `.env` 并修改相应配置：

```bash
# 文件存储路径
UPLOAD_DIR=./uploads

# 认证token
AUTH_TOKEN=your_secret_token_here

# 最大文件大小（字节），0表示无限制
MAX_FILE_SIZE=0
```

3. 启动服务

```bash
# 在server目录下执行
python app.py
```

服务将在 `http://localhost:8000` 上运行。

### 客户端

1. 编译客户端

```bash
# 在client目录下执行
make
```

2. 使用客户端上传文件

```bash
# 上传单个文件
./uploader file.txt

# 上传多个文件
./uploader file1.txt file2.jpg

# 设置服务端URL和token
./uploader -u http://localhost:8000/upload -t your_token_here -s file.txt
```

## API 文档

服务启动后，可以通过以下地址访问API文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 功能特性

### 服务端
- ✅ 安全文件上传（路径遍历防护）
- ✅ 文件类型白名单限制
- ✅ 速率限制防DoS攻击
- ✅ Bearer Token身份认证
- ✅ 随机文件名存储防止覆盖
- ✅ 完整操作日志记录
- ✅ 安全文件权限管理
- ✅ 流式上传避免内存溢出
- ✅ 默认100MB文件大小限制

### 客户端
- ✅ 支持单个文件和批量文件上传
- ✅ 使用系统curl命令进行实际上传
- ✅ 支持上传进度显示
- ✅ 支持上传失败重试
- ✅ 支持配置服务端地址和token

### 规划功能
- 🔜 文件下载功能
- 🔜 文件列表查询
- 🔜 文件删除管理
- 🔜 文件元数据存储
- 🔜 多用户支持
- 🔜 文件分享链接

## 安全注意事项

- 建议定期更换认证token
- 生产环境中应使用HTTPS协议
- 应根据实际需求设置合理的文件大小限制
- 应定期清理上传的文件，避免存储空间不足

## 故障排除

1. **服务端启动失败**
   - 检查端口是否被占用
   - 检查依赖是否正确安装
   - 检查环境变量配置是否正确

2. **客户端上传失败**
   - 检查服务端是否正常运行
   - 检查网络连接是否正常
   - 检查token是否正确
   - 检查文件是否存在且可读

3. **文件上传后找不到**
   - 检查UPLOAD_DIR配置是否正确
   - 检查服务端权限是否足够

## 后续优化

1. 增加文件上传历史记录
2. 实现文件预览功能
3. 增加文件加密传输
4. 支持更多云存储服务
5. 实现文件分享功能