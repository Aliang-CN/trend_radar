"""
检查和运行脚本 - 自动检查环境并运行程序
"""

import sys
import subprocess
import os

def check_python():
    """检查Python版本"""
    print("=" * 60)
    print("检查Python环境...")
    print("=" * 60)
    print(f"Python版本: {sys.version}")
    print(f"Python路径: {sys.executable}")
    print()
    return True

def install_requirements():
    """安装依赖"""
    print("=" * 60)
    print("检查并安装依赖...")
    print("=" * 60)
    
    required_packages = {
        'yaml': 'pyyaml',
        'requests': 'requests',
        'bs4': 'beautifulsoup4',
        'pandas': 'pandas',
        'numpy': 'numpy',
        'jinja2': 'jinja2',
        'schedule': 'schedule',
    }
    
    missing = []
    for module, package in required_packages.items():
        try:
            if module == 'yaml':
                __import__('yaml')
            elif module == 'bs4':
                __import__('bs4')
            else:
                __import__(module)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (未安装)")
            missing.append(package)
    
    if missing:
        print(f"\n需要安装以下包: {', '.join(missing)}")
        print("正在安装...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing)
            print("依赖安装成功！")
        except subprocess.CalledProcessError as e:
            print(f"依赖安装失败: {e}")
            print("\n请手动运行以下命令安装依赖：")
            print(f"pip install {' '.join(missing)}")
            return False
    else:
        print("\n所有依赖已安装！")
    
    print()
    return True

def check_config():
    """检查配置文件"""
    print("=" * 60)
    print("检查配置文件...")
    print("=" * 60)
    
    if not os.path.exists('config/config.yaml'):
        print("  ✗ config/config.yaml 不存在")
        if os.path.exists('config/config.yaml.example'):
            print("  发现示例配置文件，正在复制...")
            import shutil
            shutil.copy('config/config.yaml.example', 'config/config.yaml')
            print("  ✓ 已创建配置文件，请编辑 config/config.yaml 填入实际配置")
        else:
            print("  错误: 示例配置文件也不存在！")
            return False
    else:
        print("  ✓ 配置文件存在")
    
    if not os.path.exists('config/ai_drama_keywords.txt'):
        print("  ✗ 关键词文件不存在")
        return False
    else:
        print("  ✓ 关键词文件存在")
    
    print()
    return True

def run_main():
    """运行主程序"""
    print("=" * 60)
    print("启动AI短剧舆情监控系统")
    print("=" * 60)
    print()
    
    try:
        # 导入主程序
        from main import AIDramaMonitor
        
        # 创建监控实例
        monitor = AIDramaMonitor()
        
        # 运行一次（测试模式）
        print("运行模式: 单次运行（测试）")
        print()
        monitor.run()
        
        print()
        print("=" * 60)
        print("运行完成！")
        print("=" * 60)
        print()
        print("提示：")
        print("- 使用 'python main.py --once' 进行单次运行")
        print("- 使用 'python main.py' 启动定时任务")
        
    except Exception as e:
        print(f"运行出错: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

def main():
    """主函数"""
    try:
        # 检查Python
        if not check_python():
            return
        
        # 安装依赖
        if not install_requirements():
            print("\n请先安装依赖后再运行程序")
            return
        
        # 检查配置
        if not check_config():
            print("\n请先配置好配置文件")
            return
        
        # 运行主程序
        run_main()
        
    except KeyboardInterrupt:
        print("\n\n程序已中断")
    except Exception as e:
        print(f"\n发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    main()

