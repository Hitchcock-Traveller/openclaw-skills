# VoxCPM 2 TTS Skill

VoxCPM 2 本地语音合成引擎 - 零成本、高质量、多语言。

## 功能

- **文本转语音**: 支持 30 种语言 + 9 种中文方言
- **音色设计**: 用自然语言描述创建全新音色
- **声音克隆**: 从参考音频克隆声音
- **48kHz 高保真输出**
- **完全免费开源**

## 快速开始

### 1. 启动 TTS 服务器

```bash
cd C:/Users/rog/.openclaw/skills/voxcpm-tts-server
python voxcpm_tts_server.py
```

服务器将在 `http://127.0.0.1:8300` 启动。

**首次运行会自动下载模型（约几GB），之后会缓存到本地。**

### 2. API 接口

| 端点 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/v1/models` | GET | 列出可用模型 |
| `/v1/audio/speech` | POST | 生成语音（返回 WAV） |
| `/v1/audio/speech/base64` | POST | 生成语音（返回 base64） |

### 3. 使用示例

**生成中文语音:**
```bash
curl -X POST http://127.0.0.1:8300/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input": "你好，这是VoxCPM 2语音合成"}' \
  -o speech.wav
```

**音色设计:**
```bash
curl -X POST http://127.0.0.1:8300/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input": "欢迎使用语音合成", "voice": "年轻女性，声音温柔甜美"}' \
  -o speech.wav
```

**英文语音:**
```bash
curl -X POST http://127.0.0.1:8300/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input": "Hello, this is VoxCPM 2 voice synthesis"}' \
  -o speech.wav
```

## 配置 OpenClaw 使用 VoxCPM TTS

编辑 `C:/Users/rog/.openclaw/openclaw.json`，在 `providers` 中添加：

```json
{
  "voxcpm": {
    "type": "openai-compatible",
    "baseUrl": "http://127.0.0.1:8300/v1",
    "apiKey": "not-needed",
    "models": {
      "default": "voxcpm2"
    }
  }
}
```

然后在技能中使用 `provider: voxcpm`。

## 支持的语言

### 全球语言 (30种)
中文、英语、日语、韩语、法语、德语、西班牙语、俄语、阿拉伯语、葡萄牙语、意大利语、越南语、泰语、印尼语、马来语、菲律宾语、印地语、荷兰语、波兰语、土耳其语、希腊语、希伯来语、丹麦语、芬兰语、瑞典语、挪威语、缅甸语、高棉语、老挝语、斯瓦希里语

### 中国方言 (9种)
四川话、粤语、吴语、东北话、河南话、陕西话、山东话、天津话、闽南语

## 音色设计示例

| 描述 | 效果 |
|------|------|
| `年轻女性，声音温柔甜美` | 温柔女声 |
| `浑厚低沉的口音男声，语速慢` | 成熟男声 |
| `听着像个活泼的小姐姐在耳边轻快地说话` | 活泼女声 |
| `稍快一点，欢快的语气` | 欢快风格 |

## 系统要求

- Python 3.10+
- PyTorch 2.5+
- CUDA 12.0+ (GPU 推荐，CPU 也可运行)
- 显存: ~8GB (RTX 4060 以上)
- 你的 RTX 5080 16GB 绑绑够！

## 项目信息

- **模型**: [VoxCPM 2](https://huggingface.co/openbmb/VoxCPM2)
- **开源协议**: Apache-2.0
- **开发团队**: 面壁智能 + 清华大学人机语音交互实验室
