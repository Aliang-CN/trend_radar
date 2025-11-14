"""
环境测试脚本 - 检查Python环境和依赖
"""

import sys

print("=" * 60)
print("Python环境检查")
print("=" * 60)
print(f"Python版本: {sys.version}")
print(f"Python路径: {sys.executable}")
print()

# 检查必需的依赖
required_packages = [
    'yaml',
    'requests',
    'bs4',
    'pandas',
    'numpy',
    'jinja2',
    'schedule',
]

print("检查依赖包...")
missing_packages = []

for package in required_packages:
    try:
        if package == 'yaml':
            __import__('yaml')
        elif package == 'bs4':
            __import__('bs4')
        else:
            __import__(package)
        print(f"  ✓ {package}")
    except ImportError:
        print(f"  ✗ {package} (未安装)")
        missing_packages.append(package)

print()

if missing_packages:
    print("缺少以下依赖包，请运行以下命令安装：")
    print(f"pip install {' '.join(missing_packages)}")
    print()
    print("或者安装所有依赖：")
    print("pip install -r requirements.txt")
else:
    print("所有依赖已安装！")
    print()
    print("可以运行主程序：")
    print("python main.py --once")

