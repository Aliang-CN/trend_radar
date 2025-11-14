@echo off
chcp 65001 >nul
echo ========================================
echo AI短剧舆情监控系统
echo ========================================
echo.

REM 尝试不同的Python命令
set PYTHON_CMD=
where python >nul 2>&1 && set PYTHON_CMD=python
if "%PYTHON_CMD%"=="" where python3 >nul 2>&1 && set PYTHON_CMD=python3
if "%PYTHON_CMD%"=="" where py >nul 2>&1 && set PYTHON_CMD=py

if "%PYTHON_CMD%"=="" (
    echo 错误: 未找到Python命令
    echo 请确保Python已安装并添加到PATH
    echo.
    echo 可以尝试:
    echo   1. 安装Python: https://www.python.org/downloads/
    echo   2. 或使用完整路径运行Python
    pause
    exit /b 1
)

echo 使用Python命令: %PYTHON_CMD%
%PYTHON_CMD% --version
echo.

REM Check dependencies
echo Checking dependencies...
%PYTHON_CMD% -c "import requests" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖（这可能需要几分钟）...
    %PYTHON_CMD% -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    if errorlevel 1 (
        echo.
        echo 依赖安装失败，请手动运行:
        echo pip install -r requirements.txt
        echo.
        pause
        exit /b 1
    )
) else (
    echo 依赖已安装
)
echo.

REM 运行程序
echo 启动监控系统...
echo.
%PYTHON_CMD% main.py --once

echo.
echo 程序运行完成
pause

