#!/usr/bin/env python3
"""
maxdo-opencode - 通过飞书远程控制 OpenCode 执行开发任务

功能：
1. 创建 OpenCode 会话
2. 异步发送开发指令
3. 轮询获取执行结果
4. 返回结果给调用者
"""

import json
import sys
import time
import urllib.request
import urllib.error
from typing import Optional, Dict, Any, List

# 配置
OPENCODE_SERVER = "http://127.0.0.1:4096"
POLL_INTERVAL = 5  # 轮询间隔 (秒)
MAX_POLL_ATTEMPTS = 60  # 最大轮询次数
TIMEOUT = 30  # HTTP 请求超时 (秒)


class OpenCodeClient:
    """OpenCode Server API 客户端"""

    def __init__(self, server_url: str = OPENCODE_SERVER):
        self.server_url = server_url.rstrip("/")
        self.session_id: Optional[str] = None

    def health_check(self) -> Dict[str, Any]:
        """检查服务器健康状态"""
        return self._get("/global/health")

    def create_session(self, title: Optional[str] = None) -> Dict[str, Any]:
        """创建新会话"""
        body = {}
        if title:
            body["title"] = title

        result = self._post("/session", body if body else None)
        if result and "id" in result:
            self.session_id = result["id"]
        return result

    def send_async(self, message: str, agent: Optional[str] = None) -> bool:
        """
        异步发送消息，不等待执行结果
        POST /session/:id/prompt_async
        """
        if not self.session_id:
            raise ValueError("No session created. Call create_session() first.")

        body = {"parts": [{"type": "text", "text": message}]}
        if agent:
            body["agent"] = agent

        try:
            self._post(f"/session/{self.session_id}/prompt_async", body)
            return True
        except Exception as e:
            print(f"Error sending async message: {e}", file=sys.stderr)
            return False

    def get_messages(self, limit: int = 20) -> List[Dict[str, Any]]:
        """
        获取会话消息
        GET /session/:id/message
        """
        if not self.session_id:
            raise ValueError("No session created. Call create_session() first.")

        return self._get(f"/session/{self.session_id}/message?limit={limit}")

    def get_session_status(self) -> Dict[str, Any]:
        """获取会话状态"""
        if not self.session_id:
            raise ValueError("No session created. Call create_session() first.")

        return self._get(f"/session/{self.session_id}")

    def _get(self, path: str) -> Any:
        """GET 请求"""
        url = f"{self.server_url}{path}"
        try:
            req = urllib.request.Request(url)
            req.add_header("Content-Type", "application/json")
            with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8") if e.fp else ""
            raise Exception(f"HTTP {e.code}: {error_body}")
        except Exception as e:
            raise Exception(f"Request failed: {e}")

    def _post(self, path: str, body: Optional[Dict[str, Any]] = None) -> Any:
        """POST 请求"""
        url = f"{self.server_url}{path}"
        data = json.dumps(body).encode("utf-8") if body else None

        try:
            req = urllib.request.Request(
                url, data=data, headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
                if response.status == 204:
                    return None
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8") if e.fp else ""
            raise Exception(f"HTTP {e.code}: {error_body}")
        except Exception as e:
            raise Exception(f"Request failed: {e}")


def execute_opencode_task(message: str, title: Optional[str] = None) -> Dict[str, Any]:
    """
    执行 OpenCode 开发任务的主函数

    Args:
        message: 开发指令
        title: 可选的会话标题

    Returns:
        包含执行结果的字典
    """
    client = OpenCodeClient()

    # 1. 健康检查
    try:
        health = client.health_check()
        if not health.get("healthy"):
            return {"success": False, "error": f"OpenCode Server 不健康: {health}"}
    except Exception as e:
        return {"success": False, "error": f"无法连接到 OpenCode Server: {e}"}

    # 2. 创建会话
    try:
        session = client.create_session(title=title or "飞书远程任务")
        session_id = session.get("id")
        if not session_id:
            return {"success": False, "error": f"创建会话失败: {session}"}
    except Exception as e:
        return {"success": False, "error": f"创建会话失败: {e}"}

    # 3. 异步发送消息
    try:
        client.send_async(message)
    except Exception as e:
        return {
            "success": False,
            "error": f"发送消息失败: {e}",
            "session_id": session_id,
        }

    # 4. 轮询获取结果
    start_time = time.time()
    last_message_count = 0

    for attempt in range(MAX_POLL_ATTEMPTS):
        time.sleep(POLL_INTERVAL)

        try:
            messages = client.get_messages(limit=10)
            if messages and len(messages) > last_message_count:
                last_message_count = len(messages)

                # 检查是否有完整响应
                latest = messages[-1]
                if latest.get("info", {}).get("role") == "assistant":
                    # 解析结果
                    result = parse_messages(messages)
                    return {"success": True, "session_id": session_id, "result": result}
        except Exception as e:
            return {
                "success": False,
                "error": f"获取结果失败: {e}",
                "session_id": session_id,
            }

        # 超时检查
        if time.time() - start_time > MAX_POLL_ATTEMPTS * POLL_INTERVAL:
            return {"success": False, "error": "执行超时", "session_id": session_id}

    return {
        "success": False,
        "error": "未能在规定时间内获取结果",
        "session_id": session_id,
    }


def parse_messages(messages: List[Dict[str, Any]]) -> Dict[str, Any]:
    """解析消息列表，提取关键信息"""
    result = {
        "files_created": [],
        "files_modified": [],
        "terminal_output": [],
        "response_text": "",
    }

    for msg in messages:
        parts = msg.get("parts", [])
        for part in parts:
            if part.get("type") == "text":
                result["response_text"] += part.get("text", "")
            elif part.get("type") == "tool_result":
                tool_name = part.get("name", "unknown")
                tool_input = part.get("input", {})

                # 尝试提取文件操作信息
                if "path" in tool_input:
                    if "create" in str(tool_input).lower():
                        result["files_created"].append(tool_input["path"])
                    elif (
                        "edit" in str(tool_input).lower()
                        or "write" in str(tool_input).lower()
                    ):
                        result["files_modified"].append(tool_input["path"])

                # 终端输出
                if tool_name in ["bash", "shell", "command"]:
                    if "output" in tool_input:
                        result["terminal_output"].append(tool_input["output"])

    return result


def format_result_for_feishu(result: Dict[str, Any]) -> str:
    """格式化结果用于飞书消息"""
    if not result.get("success"):
        return f"[X] 执行失败\n\n错误: {result.get('error', '未知错误')}"

    content = result.get("result", {})
    session_id = result.get("session_id", "")

    message = "[OK] 执行完成\n\n"

    if content.get("response_text"):
        text = content["response_text"]
        # 截断过长输出
        if len(text) > 2000:
            text = text[:2000] + "\n\n...(输出过长已截断)"
        message += f"执行结果:\n{text}\n\n"

    if content.get("files_created"):
        message += "创建的文件:\n"
        for f in content["files_created"][:10]:
            message += f"  - {f}\n"
        message += "\n"

    if content.get("files_modified"):
        message += "修改的文件:\n"
        for f in content["files_modified"][:10]:
            message += f"  - {f}\n"
        message += "\n"

    if content.get("terminal_output"):
        output = "\n".join(content["terminal_output"])[:500]
        message += f"终端输出:\n```\n{output}\n```\n\n"

    message += f"Session ID: `{session_id}`"

    return message


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python maxdo_opencode.py <开发指令> [会话标题]")
        sys.exit(1)

    message = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else None

    result = execute_opencode_task(message, title)
    feishu_message = format_result_for_feishu(result)

    # 输出 JSON 格式供 Skill 调用
    print(
        json.dumps(
            {
                "success": result["success"],
                "message": feishu_message,
                "session_id": result.get("session_id", ""),
                "raw_result": result,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
