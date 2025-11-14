@echo off
REM AI短剧舆情监控系统 - Windows启动脚本

echo ========================================
echo AI短剧舆情监控系统
echo ========================================
echo.

REM 检查配置文件是否存在
if not exist "config\config.yaml" (
    echo 错误: 配置文件不存在！
    echo 请先复制 config\config.yaml.example 为 config\config.yaml 并配置
    pause
    exit /b 1
)

REM 检查Python是否安装
where python >nul 2>&1
if errorlevel 1 (
    REM 尝试python3
    where python3 >nul 2>&1
    if errorlevel 1 (
        echo 错误: 未找到Python，请先安装Python 3.7+
        echo 下载地址: https://www.python.org/downloads/
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python3
    )
) else (
    set PYTHON_CMD=python
)

REM 检查依赖是否安装
%PYTHON_CMD% -c "import requests" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖...
    %PYTHON_CMD% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo 依赖安装失败！
        pause
        exit /b 1
    )
)

REM 运行程序
echo 启动监控系统...
echo.
%PYTHON_CMD% main.py

pause

