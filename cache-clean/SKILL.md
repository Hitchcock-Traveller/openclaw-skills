---
name: cache-clean
description: 缓存清理助手。当用户提到清理缓存、清理C盘、释放空间、clean cache、清理Temp、清理pip缓存、清理npm缓存、清理uv缓存时使用。自动清理以下内容：系统Temp文件夹、pip cache、npm cache、uv cache。
---

# Cache Clean

当用户要求清理缓存、释放C盘空间时，执行以下清理操作：

## 清理项目

### 1. Temp 文件夹
```powershell
Remove-Item "$env:LOCALAPPDATA\Temp\*" -Recurse -Force -ErrorAction SilentlyContinue
```

### 2. pip cache
```bash
pip cache purge
```

### 3. npm cache
```bash
npm cache clean --force
```

### 4. uv cache
```bash
uv cache clean
```

## 执行流程

1. 先执行上面的命令清理所有缓存
2. 然后检查 C 盘空间：
```powershell
Get-PSDrive C | Select-Object Name, @{N='Used(GB)';E={[math]::Round($_.Used/1GB,2)}}, @{N='Free(GB)';E={[math]::Round($_.Free/1GB,2)}}, @{N='Total(GB)';E={[math]::Round(($_.Used+$_.Free)/1GB,2)}}
```

## 向用户汇报

清理完成后，汇报：
- 每项清理释放的空间（MB/GB）
- 清理前后的 C 盘可用空间对比
- 总共释放的空间

## 注意事项

- 所有清理命令都有 `-ErrorAction SilentlyContinue`，不会因为某个文件夹被占用而中断
- Ollama 模型（已在 D:\JZDSKit\llm_models）不会被清理
- 不会误删任何重要文件
