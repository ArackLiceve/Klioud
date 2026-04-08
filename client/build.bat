@echo off
echo Compiling uploader client...

gcc -o uploader.exe uploader.c -Wall -fexec-charset=utf-8

if %errorlevel% equ 0 (
    echo Compilation successful!
    echo Run '.\uploader.exe' to upload files
) else (
    echo Compilation failed!
    echo Please make sure gcc is installed and in your PATH
    exit /b 1
)