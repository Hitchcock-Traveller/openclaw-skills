#!/usr/bin/env python3
"""
OpenCode + OpenClaw 诊断脚本
自动检测和修复常见问题
"""

import subprocess
import json
import sys
from typing import Tuple, Dict, Any


def run_cmd(cmd: str, timeout: int = 10) -> Tuple[bool, str]:
    """执行命令并返回 (成功, 输出)"""
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=timeout
        )
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as e:
        return False, str(e)


def check_openclaw_gateway() -> Dict[str, Any]:
    """检查 OpenClaw Gateway 状态"""
    # 检查 HTTP 端点
    http_ok, http_output = run_cmd(
        "curl -s --connect-timeout 3 http://127.0.0.1:18789/"
    )

    # 检查 OpenClaw status
    status_ok, status_output = run_cmd("openclaw status", timeout=30)

    feishu_ok = False
    gateway_running = False

    if status_ok:
        if "Feishu" in status_output and "OK" in status_output:
            feishu_ok = True
        if "Runtime: stopped" in status_output:
            # NSSM stopped 不一定是真的问题，要看 HTTP 是否响应
            gateway_running = http_ok
        else:
            gateway_running = True

    return {
        "name": "OpenClaw Gateway",
        "http_responding": http_ok,
        "feishu_connected": feishu_ok,
        "status_output": status_output[:500]
        if len(status_output) > 500
        else status_output,
    }


def check_opencode_server() -> Dict[str, Any]:
    """检查 OpenCode Server 状态"""
    health_ok, health_output = run_cmd("curl -s http://127.0.0.1:4096/global/health")

    version = None
    healthy = False

    if health_ok:
        try:
            data = json.loads(health_output)
            healthy = data.get("healthy", False)
            version = data.get("version")
        except:
            pass

    return {
        "name": "OpenCode Server",
        "healthy": healthy,
        "version": version,
        "raw_output": health_output[:200],
    }


def diagnose_and_fix() -> Dict[str, Any]:
    """执行完整诊断"""
    results = {
        "openclaw": check_openclaw_gateway(),
        "opencode": check_opencode_server(),
        "fixes_applied": [],
        "remaining_issues": [],
    }

    # 如果 OpenClaw Gateway HTTP 不响应，尝试重启
    if not results["openclaw"]["http_responding"]:
        restart_ok, restart_output = run_cmd("openclaw gateway restart", timeout=30)
        if restart_ok:
            results["fixes_applied"].append("尝试重启 OpenClaw Gateway")
        else:
            results["remaining_issues"].append("OpenClaw Gateway 未运行且重启失败")

    # 如果 OpenCode Server 不健康
    if not results["opencode"]["healthy"]:
        results["remaining_issues"].append("OpenCode Server 未运行或未响应健康检查")

    return results


def print_report(results: Dict[str, Any]):
    """打印诊断报告"""
    print("## 诊断报告\n")

    # OpenClaw Gateway
    oc = results["openclaw"]
    print("### OpenClaw Gateway")
    print(f"| 项目 | 状态 |")
    print(f"|------|------|")
    print(f"| HTTP 响应 | {'✅ 正常' if oc['http_responding'] else '❌ 失败'} |")
    print(f"| Feishu 连接 | {'✅ 已连接' if oc['feishu_connected'] else '⚠️ 未连接'} |")
    print()

    # OpenCode Server
    os = results["opencode"]
    print("### OpenCode Server")
    print(f"| 项目 | 状态 |")
    print(f"|------|------|")
    print(f"| 健康状态 | {'✅ 正常' if os['healthy'] else '❌ 失败'} |")
    if os["version"]:
        print(f"| 版本 | {os['version']} |")
    print()

    # 修复措施
    if results["fixes_applied"]:
        print("### 已修复的问题")
        for fix in results["fixes_applied"]:
            print(f"- {fix}")
        print()

    # 仍有问题
    if results["remaining_issues"]:
        print("### 仍需手动处理")
        for issue in results["remaining_issues"]:
            print(f"- ❌ {issue}")
        print()

        print("**手动修复命令：**")
        print("```bash")
        print("# 重启 Gateway")
        print("openclaw gateway restart")
        print()
        print("# 启动 OpenCode Server")
        print("opencode")
        print("```")


if __name__ == "__main__":
    print("正在诊断 OpenClaw + OpenCode 环境...\n")
    results = diagnose_and_fix()
    print_report(results)
