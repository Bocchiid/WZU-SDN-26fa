# dnac_config.py

# ============================================================
# Step 1: 公共沙箱地址
# Change DNAC IP to the one you are using
DNAC_IP = "sandboxdnac.cisco.com"
DNAC_PORT = 443

# ============================================================
# Step 2: 公共沙箱账号
# Enter user name and password to get a service ticket
# If you assign username, password, and version here,
# you don't need to pass parameter when calling
USERNAME = "devnetuser"
PASSWORD = "Cisco123!"
VERSION = "v1"

# ============================================================
# Step 3: 专属沙箱配置
# DevNet 预约后通过 VPN 访问 10.10.20.185
# 原公共沙箱配置已注释，方便对比
# ============================================================
# DNAC_IP = "10.10.20.185"      # 专属沙箱 DNA Center 地址
# DNAC_PORT = 443               # HTTPS 端口
# USERNAME = "administrator"    # 专属沙箱管理员账号
# PASSWORD = "Cisco1234!"       # 专属沙箱默认密码（报告里可打码）
# VERSION = "v1"                # API 版本
