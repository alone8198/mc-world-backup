#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minecraft 服务器存档备份脚本
通过 SFTP 连接远程服务器并备份存档到本地
"""

import os
import sys
import paramiko
from datetime import datetime

def log(msg):
    """打印带时间戳的日志"""
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")

def sftp_download_dir(sftp, remote_dir, local_dir):
    """
    递归下载远程目录到本地
    """
    if not os.path.exists(local_dir):
        os.makedirs(local_dir)
        log(f"创建本地目录: {local_dir}")

    try:
        items = sftp.listdir_attr(remote_dir)
    except Exception as e:
        log(f"无法列出目录 {remote_dir}: {e}")
        return

    for item in items:
        remote_path = f"{remote_dir}/{item.filename}"
        local_path = os.path.join(local_dir, item.filename)

        # 检查是否是目录（通过尝试进入目录）
        try:
            sftp.listdir(remote_path)
            is_dir = True
        except:
            is_dir = False

        if is_dir:
            # 是目录，递归下载
            sftp_download_dir(sftp, remote_path, local_path)
        else:
            # 是文件，下载
            try:
                sftp.get(remote_path, local_path)
                log(f"下载: {remote_path}")
            except Exception as e:
                log(f"下载失败 {remote_path}: {e}")

def main():
    # 从环境变量读取配置
    sftp_host = os.environ.get("SFTP_HOST")
    sftp_port = int(os.environ.get("SFTP_PORT", "22"))
    sftp_user = os.environ.get("SFTP_USER")
    sftp_pass = os.environ.get("SFTP_PASS")
    sftp_key = os.environ.get("SFTP_KEY")  # SSH 私钥内容（可选）
    world_path = os.environ.get("WORLD_PATH")  # 远程服务器上的世界路径
    backup_dir = os.environ.get("BACKUP_DIR", "backups")  # 本地备份目录

    # 检查必填参数
    if not all([sftp_host, sftp_user, world_path]):
        log("错误: 缺少必填环境变量")
        log("请设置: SFTP_HOST, SFTP_USER, WORLD_PATH")
        log("密码或密钥至少提供一个: SFTP_PASS 或 SFTP_KEY")
        sys.exit(1)

    if not sftp_pass and not sftp_key:
        log("错误: 必须提供 SFTP_PASS 或 SFTP_KEY")
        sys.exit(1)

    log(f"开始连接 {sftp_host}:{sftp_port}...")

    try:
        # 创建 SSH 客户端
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        if sftp_key:
            # 使用私钥认证
            import io
            key_file = io.StringIO(sftp_key)
            private_key = paramiko.RSAKey.from_private_key(key_file)
            ssh.connect(sftp_host, port=sftp_port, username=sftp_user, pkey=private_key)
        else:
            # 使用密码认证
            ssh.connect(sftp_host, port=sftp_port, username=sftp_user, password=sftp_pass)

        log("SSH 连接成功")

        # 创建 SFTP 客户端
        sftp = ssh.open_sftp()

        # 创建带时间戳的备份目录
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        local_backup_dir = os.path.join(backup_dir, timestamp)
        log(f"备份目录: {local_backup_dir}")

        # 下载世界存档
        log(f"开始下载: {world_path}")
        sftp_download_dir(sftp, world_path, local_backup_dir)

        # 关闭连接
        sftp.close()
        ssh.close()
        log("SFTP 连接已关闭")

        log("备份完成 ✅")

    except paramiko.AuthenticationException:
        log("认证失败：用户名或密码错误")
        sys.exit(1)
    except paramiko.SSHException as e:
        log(f"SSH 错误: {e}")
        sys.exit(1)
    except Exception as e:
        log(f"未知错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
