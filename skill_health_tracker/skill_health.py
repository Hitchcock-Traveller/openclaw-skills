#!/usr/bin/env python3
"""
skill_health_tracker - 分析 OpenClaw session 日志，生成 Skill 健康报告
支持 Tool 级别执行统计
"""

import argparse
import json
import os
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="OpenClaw Skill 健康分析器")
    parser.add_argument("--agent", type=str, help="指定 Agent ID")
    parser.add_argument("--since", type=int, help="只分析最近 N 小时")
    return parser.parse_args()


def get_sessions_dir():
    """获取 sessions 目录路径"""
    base = Path(os.path.expanduser("~/.openclaw/agents"))
    return base


def parse_jsonl_line(line):
    """解析单行 JSONL"""
    try:
        return json.loads(line.strip())
    except (json.JSONDecodeError, TypeError):
        return None


def classify_error(error_message):
    """分类错误类型"""
    if not error_message:
        return "Unknown"

    msg_lower = error_message.lower()
    if "timed out" in msg_lower or "timeout" in msg_lower:
        return "API Timeout"
    elif "rate limit" in msg_lower:
        return "Rate Limit"
    elif "auth" in msg_lower or "unauthorized" in msg_lower:
        return "Auth Error"
    elif "not found" in msg_lower or "404" in msg_lower:
        return "Not Found"
    elif "enoent" in msg_lower or "no such file" in msg_lower:
        return "File Not Found"
    else:
        return "API Error"


def analyze_session_file(filepath, since_hours=None):
    """分析单个 session 文件"""
    errors = []
    total_requests = 0

    # Tool 执行统计
    tool_stats = Counter()  # {toolName: {"success": N, "error": N}}

    cutoff_time = None
    if since_hours:
        cutoff_time = datetime.now() - timedelta(hours=since_hours)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            record = parse_jsonl_line(line)
            if not record:
                continue

            if record.get("type") != "message":
                continue

            msg = record.get("message", {})
            role = msg.get("role")

            # 检查时间过滤
            ts_str = record.get("timestamp")
            if since_hours and cutoff_time and ts_str:
                try:
                    ts = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                    if ts.replace(tzinfo=None) < cutoff_time:
                        continue
                except (ValueError, TypeError):
                    pass

            # 分析 assistant message (API 请求)
            if role == "assistant":
                total_requests += 1
                if msg.get("stopReason") == "error":
                    error_msg = msg.get("errorMessage", "")
                    errors.append(
                        {
                            "timestamp": ts_str,
                            "error": error_msg,
                            "type": classify_error(error_msg),
                        }
                    )

            # 分析 toolResult (Tool 执行结果)
            elif role == "toolResult":
                tool_name = msg.get("toolName", "unknown")
                is_error = msg.get("isError", False)

                if tool_name not in tool_stats:
                    tool_stats[tool_name] = {"success": 0, "error": 0}

                if is_error:
                    tool_stats[tool_name]["error"] += 1
                else:
                    tool_stats[tool_name]["success"] += 1

    return total_requests, errors, tool_stats


def analyze_all_sessions(agent_id=None, since_hours=None):
    """分析所有 session 文件"""
    sessions_dir = get_sessions_dir()
    total_requests = 0
    all_errors = []
    aggregated_tool_stats = Counter()

    # 确定要扫描的 agent
    if agent_id:
        agent_dirs = [sessions_dir / agent_id / "sessions"]
    else:
        agent_dirs = []
        for agent_path in sessions_dir.iterdir():
            if agent_path.is_dir():
                sessions_path = agent_path / "sessions"
                if sessions_path.exists():
                    agent_dirs.append(sessions_path)

    for sessions_path in agent_dirs:
        if not sessions_path.exists():
            continue

        agent_name = sessions_path.parent.name

        for session_file in sessions_path.glob("*.jsonl"):
            # 跳过备份文件
            if ".reset." in session_file.name or ".deleted." in session_file.name:
                continue

            file_total, file_errors, file_tool_stats = analyze_session_file(
                session_file, since_hours
            )
            total_requests += file_total

            for err in file_errors:
                err["agent"] = agent_name
                err["session"] = session_file.name
                all_errors.append(err)

            # 合并 tool 统计
            for tool_name, stats in file_tool_stats.items():
                if tool_name not in aggregated_tool_stats:
                    aggregated_tool_stats[tool_name] = {"success": 0, "error": 0}
                aggregated_tool_stats[tool_name]["success"] += stats["success"]
                aggregated_tool_stats[tool_name]["error"] += stats["error"]

    return total_requests, all_errors, aggregated_tool_stats


def generate_report(total, errors, tool_stats):
    """生成健康报告"""
    error_rate = (len(errors) / total * 100) if total > 0 else 0

    # 健康状态
    if error_rate < 5:
        health = "🟢良好"
    elif error_rate < 15:
        health = "🟡注意"
    else:
        health = "🔴异常"

    # 错误类型统计
    error_types = Counter(e["type"] for e in errors)
    top_errors = error_types.most_common(5)

    # 生成报告
    lines = [
        "# Skill 健康报告",
        "",
        "## 总体状态",
        f"- 总请求数: {total}",
        f"- 错误数: {len(errors)}",
        f"- 错误率: {error_rate:.1f}%",
        f"- 健康状态: {health}",
        "",
    ]

    # Tool 执行统计
    lines.append("## Tool 执行统计")
    if tool_stats:
        lines.append("| Tool | 成功 | 错误 | 成功率 |")
        lines.append("|------|------|------|--------|")

        total_calls = sum(s["success"] + s["error"] for s in tool_stats.values())
        sorted_tools = sorted(
            tool_stats.items(),
            key=lambda x: x[1]["success"] + x[1]["error"],
            reverse=True,
        )

        for tool_name, stats in sorted_tools:
            success = stats["success"]
            error = stats["error"]
            total_tool = success + error
            success_rate = (success / total_tool * 100) if total_tool > 0 else 0
            lines.append(f"| {tool_name} | {success} | {error} | {success_rate:.0f}% |")
    else:
        lines.append("* 无 Tool 调用记录*")

    lines.append("")
    lines.append("## Top 5 错误")

    if top_errors:
        total_errors = len(errors)
        for i, (err_type, count) in enumerate(top_errors, 1):
            pct = count / total_errors * 100
            lines.append(f'{i}. "{err_type}" - {count}次 ({pct:.0f}%)')
    else:
        lines.append("* 无错误记录*")

    lines.append("")
    lines.append("## 错误详情")

    if errors:
        # 显示最近5条错误
        for err in errors[:5]:
            lines.append(f"- [{err['agent']}] {err['timestamp']}: {err['error'][:100]}")
    else:
        lines.append("* 无错误记录*")

    lines.append("")
    lines.append("## 建议")

    # 根据错误类型生成建议
    suggestions = []
    if error_types.get("API Timeout", 0) > 0:
        suggestions.append("1. 关注 API 超时问题，考虑增加超时时间或检查网络状态")
    if error_types.get("Rate Limit", 0) > 0:
        suggestions.append("2. 检测到限流错误，建议添加请求间隔或使用缓存")
    if error_types.get("Auth Error", 0) > 0:
        suggestions.append("3. 认证错误，请检查 API Key 配置是否正确")
    if error_types.get("File Not Found", 0) > 0:
        suggestions.append("4. 检测到文件不存在错误，检查路径配置")
    if not suggestions:
        suggestions.append("1. 系统运行正常，继续保持")

    lines.extend(suggestions)

    return "\n".join(lines)


def main():
    # 设置 UTF-8 输出
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    args = parse_args()

    total, errors, tool_stats = analyze_all_sessions(
        agent_id=args.agent, since_hours=args.since
    )

    report = generate_report(total, errors, tool_stats)
    print(report)


if __name__ == "__main__":
    main()
