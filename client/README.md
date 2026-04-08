# 文件上传客户端

## 功能特性

- 支持单个文件和批量文件上传
- 使用系统curl命令进行实际上传
- 支持上传进度显示
- 支持上传失败重试
- 支持配置文件存储服务端地址和token

## 编译方法

```bash
# 在client目录下执行
make
```

## 使用方法

### 基本用法

```bash
# 上传单个文件
./uploader file.txt

# 上传多个文件
./uploader file1.txt file2.jpg file3.pdf
```

### 命令行选项

- `-u, --url <url>`: 设置服务端URL
- `-t, --token <token>`: 设置认证token
- `-r, --retries <n>`: 设置最大重试次数
- `-p, --progress`: 显示上传进度
- `-q, --quiet`: 隐藏上传进度
- `-s, --save`: 保存当前配置
- `-h, --help`: 显示帮助信息

### 示例

```bash
# 设置服务端URL并保存配置
./uploader -u http://localhost:8000/upload -s

# 设置token并保存配置
./uploader -t your_token_here -s

# 上传文件并显示进度
./uploader -p file.txt

# 上传多个文件，使用自定义重试次数
./uploader -r 5 file1.txt file2.txt
```

## 配置文件

客户端会在当前目录创建一个 `.uploader_config` 文件来存储配置信息，包括：

- `server_url`: 服务端URL
- `token`: 认证token
- `max_retries`: 最大重试次数
- `show_progress`: 是否显示进度

默认配置：

```
server_url=http://localhost:8000/upload
token=test_token_123
max_retries=3
show_progress=1
```