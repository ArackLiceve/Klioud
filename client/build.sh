#!/bin/bash
echo "Compiling uploader client..."

# 检测操作系统
if [[ "$OSTYPE" == "linux-gnu"* || "$OSTYPE" == "darwin"* ]]; then
    # Linux或Mac平台
    gcc -o uploader uploader.c -Wall
    
    if [ $? -eq 0 ]; then
        echo "Compilation successful!"
        echo "Run './uploader' to upload files"
        chmod +x uploader
    else
        echo "Compilation failed!"
        echo "Please make sure gcc is installed"
        exit 1
    fi
else
    echo "Unsupported platform: $OSTYPE"
    exit 1
fi