## AIOB 外呼技能

用于稳定地创建"立即外呼"与"延时外呼"任务。

## 工作流

- 在 config.json 中配置默认参数（可参考 config.json.example），包括：accessKey、secretKey、robotId、mobile、callerNum。
- 按 references/aiob-auth.md 获取 accessToken。
- 按 references/aiob-realtime-task.md 组织实时外呼请求体。
- 先按 references/extraction-rules.md 从用户自然语言中提取 mobile、name、owner_name、user_intent、schedule。
- 使用 scripts/create_realtime_call.py 发起请求（命令行参数可覆盖配置文件中的默认值）。

## 典型场景

### 1）立即外呼
采用配置优先模式。

示例（拨打配置文件中的默认手机号）：
```
python3 scripts/create_realtime_call.py --config config.json
```

示例（仅覆盖被叫手机号）：
```
python3 scripts/create_realtime_call.py --config config.json --mobile "13333333333"
```

### 2）通知某人某件事
当用户表达"打电话给张三，告诉他下午三点开会"这类需求时：
- name = "张三"
- owner_name = "李四"（表示是谁发起这通电话）
- user_intent = "下午三点开会"

### 3）提醒或催办
适用于：
- 打电话给张三，提醒他今天下班前提交周报
- 打电话给李四，告诉他快递到了
- 打电话给我，提醒我两分钟后出门

### 4）延时提醒外呼
使用 OpenClaw cron 进行一次性调度。

## 约束与防护

- 不要在用户可见回复中暴露 AK/SK 或 accessToken。
- 若接口业务码非成功，返回简洁错误原因与可执行修复建议。
- 只有"打给自己"的场景才能使用 config.json 中的默认手机号；其他目标一律要求用户明确提供号码。
- 单次实时外呼请求仅传一个被叫号码（mobile）。
