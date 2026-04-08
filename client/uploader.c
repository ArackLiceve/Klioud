#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

#ifdef _WIN32
#include <windows.h>
#define sleep(x) Sleep(x * 1000)
#endif

#define MAX_FILE_PATH 1024
#define MAX_URL 256
#define MAX_TOKEN 128
#define MAX_COMMAND 4096

// 配置结构体
typedef struct {
    char server_url[MAX_URL];
    char token[MAX_TOKEN];
    int max_retries;
    int show_progress;
} Config;

// 读取配置文件
void read_config(Config *config) {
    FILE *fp = fopen(".uploader_config", "r");
    if (fp) {
        fscanf(fp, "server_url=%s\n", config->server_url);
        fscanf(fp, "token=%s\n", config->token);
        fscanf(fp, "max_retries=%d\n", &config->max_retries);
        fscanf(fp, "show_progress=%d\n", &config->show_progress);
        fclose(fp);
    } else {
        // 默认配置
        strcpy(config->server_url, "http://localhost:8000/upload");
        strcpy(config->token, "test_token_123");
        config->max_retries = 3;
        config->show_progress = 1;
    }
}

// 保存配置文件
void save_config(Config *config) {
    FILE *fp = fopen(".uploader_config", "w");
    if (fp) {
        fprintf(fp, "server_url=%s\n", config->server_url);
        fprintf(fp, "token=%s\n", config->token);
        fprintf(fp, "max_retries=%d\n", config->max_retries);
        fprintf(fp, "show_progress=%d\n", config->show_progress);
        fclose(fp);
    }
}

// 检查文件是否存在
int file_exists(const char *path) {
    struct stat buffer;
    return (stat(path, &buffer) == 0);
}

// 上传单个文件
int upload_file(const char *file_path, Config *config) {
    if (!file_exists(file_path)) {
        printf("Error: File %s does not exist\n", file_path);
        return 1;
    }

    char command[MAX_COMMAND];
    int retries = 0;
    int success = 0;

    // 显示配置信息
    printf("Server URL: %s\n", config->server_url);
    printf("Token: %s\n", config->token);

    while (retries < config->max_retries && !success) {
        // 构建curl命令
        if (config->show_progress) {
            snprintf(command, MAX_COMMAND, "curl -X POST -H \"Authorization: Bearer %s\" -F \"file=@%s\" %s -#", 
                     config->token, file_path, config->server_url);
        } else {
            snprintf(command, MAX_COMMAND, "curl -X POST -H \"Authorization: Bearer %s\" -F \"file=@%s\" %s -s", 
                     config->token, file_path, config->server_url);
        }

        // 显示执行的命令
        printf("Executing: %s\n", command);
        printf("Uploading %s...\n", file_path);
        int result = system(command);

        printf("Command result: %d\n", result);

        if (result == 0) {
            printf("Upload successful!\n");
            success = 1;
        } else {
            retries++;
            if (retries < config->max_retries) {
                printf("Upload failed, retrying (%d/%d)...\n", retries, config->max_retries);
                sleep(1); // 等待1秒后重试
            } else {
                printf("Upload failed after %d retries\n", config->max_retries);
            }
        }
    }

    return success ? 0 : 1;
}

// 显示帮助信息
void show_help() {
    printf("Usage: uploader [options] file1 [file2 ...]\n");
    printf("Options:\n");
    printf("  -u, --url <url>    Set server URL\n");
    printf("  -t, --token <token> Set authentication token\n");
    printf("  -r, --retries <n>  Set maximum retry attempts\n");
    printf("  -p, --progress     Show progress (default: enabled)\n");
    printf("  -q, --quiet        Hide progress\n");
    printf("  -s, --save         Save current configuration\n");
    printf("  -h, --help         Show this help message\n");
}

int main(int argc, char *argv[]) {
    Config config;
    read_config(&config);

    int save_config_flag = 0;
    int file_start_index = 1;

    // 解析命令行参数
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "-h") == 0 || strcmp(argv[i], "--help") == 0) {
            show_help();
            return 0;
        } else if (strcmp(argv[i], "-u") == 0 || strcmp(argv[i], "--url") == 0) {
            if (i + 1 < argc) {
                strcpy(config.server_url, argv[i + 1]);
                i++;
                file_start_index = i + 1;
            }
        } else if (strcmp(argv[i], "-t") == 0 || strcmp(argv[i], "--token") == 0) {
            if (i + 1 < argc) {
                strcpy(config.token, argv[i + 1]);
                i++;
                file_start_index = i + 1;
            }
        } else if (strcmp(argv[i], "-r") == 0 || strcmp(argv[i], "--retries") == 0) {
            if (i + 1 < argc) {
                config.max_retries = atoi(argv[i + 1]);
                i++;
                file_start_index = i + 1;
            }
        } else if (strcmp(argv[i], "-p") == 0 || strcmp(argv[i], "--progress") == 0) {
            config.show_progress = 1;
            file_start_index = i + 1;
        } else if (strcmp(argv[i], "-q") == 0 || strcmp(argv[i], "--quiet") == 0) {
            config.show_progress = 0;
            file_start_index = i + 1;
        } else if (strcmp(argv[i], "-s") == 0 || strcmp(argv[i], "--save") == 0) {
            save_config_flag = 1;
            file_start_index = i + 1;
        }
    }

    // 保存配置（如果需要）
    if (save_config_flag) {
        save_config(&config);
        printf("Configuration saved\n");
    }

    // 上传文件
    int total_files = argc - file_start_index;
    if (total_files <= 0) {
        printf("Error: No files specified\n");
        show_help();
        return 1;
    }

    int failed = 0;
    for (int i = file_start_index; i < argc; i++) {
        if (upload_file(argv[i], &config) != 0) {
            failed++;
        }
    }

    printf("\nUpload summary: %d/%d files uploaded successfully\n", total_files - failed, total_files);

    return failed > 0 ? 1 : 0;
}