@echo off
REM maxdo-opencode Skill - 启动 OpenCode Server
REM 确保 OpenCode Server 运行在 127.0.0.1:4096

echo Starting OpenCode Server...

REM 检查是否已在运行
netstat -an | find "127.0.0.1:4096" | find "LISTENING" >nul
if %errorlevel% equ 0 (
    echo OpenCode Server is already running on port 4096
    goto :eof
)

REM 启动 OpenCode Server
start "OpenCode Server" cmd /c "opencode serve --port 4096 --hostname 127.0.0.1"

REM 等待服务器启动
echo Waiting for server to start...
timeout /t 3 /nobreak >nul

REM 验证服务器
curl -s http://127.0.0.1:4096/global/health | find "healthy" >nul
if %errorlevel% equ 0 (
    echo OpenCode Server started successfully!
) else (
    echo Warning: Could not verify server health
)

:eof
