# uploader 使用说明

## 基本使用

```bash
# 上传单个文件
uploader file.txt

# 上传多个文件
uploader file1.txt file2.jpg file3.pdf

# 使用绝对路径上传
uploader "D:\文档\file.txt"
```

## 命令行参数

| 参数 | 说明 |
|------|------|
| `-u, --url <url>` | 设置服务端URL |
| `-t, --token <token>` | 设置认证token |
| `-r, --retries <n>` | 设置最大重试次数（默认3） |
| `-p, --progress` | 显示上传进度 |
| `-q, --quiet` | 隐藏上传进度 |
| `-s, --save` | 保存当前配置 |
| `-h, --help` | 显示帮助信息 |

## 使用示例

```bash
# 设置服务端地址并保存
uploader -u http://localhost:8001/upload -s

# 设置认证token并保存
uploader -t your_token_here -s

# 上传文件并显示进度
uploader -p document.pdf

# 上传多个文件
uploader file1.txt file2.txt file3.txt

# 自定义重试次数
uploader -r 5 important.dat
```

## 配置文件

客户端会在同级目录创建 `.uploader_config` 文件，包含：

```
server_url=http://localhost:8001/upload
token=your_token_here
max_retries=3
show_progress=1
```

配置会被后续命令使用，使用 `-s` 参数可保存新的配置值。