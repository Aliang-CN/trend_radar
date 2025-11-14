#!/bin/bash
# AI短剧舆情监控系统 - Linux/Mac启动脚本

echo "========================================"
echo "AI短剧舆情监控系统"
echo "========================================"
echo ""

# 检查配置文件是否存在
if [ ! -f "config/config.yaml" ]; then
    echo "错误: 配置文件不存在！"
    echo "请先复制 config/config.yaml.example 为 config/config.yaml 并配置"
    exit 1
fi

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python，请先安装Python 3.7+"
    exit 1
fi

# 检查依赖是否安装
if ! python3 -c "import requests" &> /dev/null; then
    echo "正在安装依赖..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "依赖安装失败！"
        exit 1
    fi
fi

# 运行程序
echo "启动监控系统..."
echo ""
python3 main.py

