# 🌍 MC World Backup

Minecraft 服务器存档自动备份工具 - 通过 SFTP 连接远程服务器并备份存档到 GitHub

## ✨ 功能特性

- 🔐 **SFTP 连接**：支持密码或 SSH 密钥认证
- 🌍 **自动备份**：定时自动下载 Minecraft 世界存档
- 📦 **版本管理**：使用 Git 管理备份历史
- ☁️ **免费托管**：基于 GitHub Actions，无需自建服务器
- 📊 **备份报告**：每次备份生成详细报告

## 🚀 快速开始

### 1️⃣ Fork 本仓库

点击右上角 **Fork** 按钮

### 2️⃣ 配置 Secrets

进入你的仓库 **Settings → Secrets and variables → Actions**，添加以下 Secrets：

| Secret 名称 | 必填 | 描述 |
|:---|:---:|:---|
| `SFTP_HOST` | ✅ | 服务器 IP 或域名 |
| `SFTP_PORT` | ❌ | SSH 端口（默认 22） |
| `SFTP_USER` | ✅ | SFTP 用户名 |
| `SFTP_PASS` | ⚠️ | 密码（与密钥二选一） |
| `SFTP_KEY` | ⚠️ | SSH 私钥（与密码二选一） |
| `WORLD_PATH` | ✅ | 远程服务器上的世界路径 |

### 3️⃣ 启用 Workflow

1. 进入 **Actions** 标签页
2. 选择 **Minecraft 存档自动备份**
3. 点击 **Enable workflow**
4. 点击 **Run workflow** 手动触发测试

## ⏰ 定时设置

默认每天凌晨 3 点（北京时间）自动备份。

编辑 `.github/workflows/backup.yml` 修改时间：

```yaml
on:
  schedule:
    - cron: '0 19 * * *'  # 修改这里的 cron 表达式
```

## 📖 使用说明

### 备份流程

1. GitHub Actions 启动
2. 通过 SFTP 连接远程服务器
3. 递归下载世界存档文件夹
4. 提交并推送到 GitHub
5. 生成备份报告

### 查看备份

```bash
# 查看备份列表
ls -lh backups/

# 查看特定备份
ls -lh backups/20260516_120000/
```

## ⚠️ 注意事项

1. **文件大小限制**：GitHub 单文件限制 100MB，仓库大小限制 5GB
2. **敏感信息**：请勿备份包含密码、Token 的配置文件
3. **备份频率**：建议每天备份一次，避免频繁提交
4. **Git LFS**：如果存档很大，建议使用 Git LFS

## 🛡️ 安全建议

- ✅ 使用 SSH 密钥认证（比密码更安全）
- ✅ 为备份创建专用用户（限制 SFTP 访问权限）
- ✅ 定期清理旧备份（避免仓库过大）
- ✅ 不要将 Secrets 暴露在日志中

## 🐛 故障排除

<details>
<summary>❌ 连接失败（点击展开）</summary>

### 排查步骤

1. 检查 `SFTP_HOST` 和 `SFTP_PORT` 是否正确
2. 检查 `SFTP_USER` 和 `SFTP_PASS`/`SFTP_KEY` 是否正确
3. 确认服务器防火墙已开放对应端口
4. 尝试手动 SFTP 连接测试

</details>

<details>
<summary>❌ 备份失败（点击展开）</summary>

### 解决方法

1. 检查 `WORLD_PATH` 路径是否正确
2. 确认 SFTP 用户有读取权限
3. 查看 Actions 日志中的详细错误
4. 尝试手动触发 `Run workflow`

</details>

## 📝 License

MIT License - 详见 [LICENSE](LICENSE)

## ⭐ 支持

如果这个项目对你有帮助，请给它一个 Star ⭐

---

Made with ❤️ by [@alone8198](https://github.com/alone8198)
