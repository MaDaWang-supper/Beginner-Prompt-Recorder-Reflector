"""
提示词优化记录工具
主程序入口
"""

import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

import tkinter as tk
from src.ui.main_window import MainWindow


def main():
    """主函数"""
    # 创建主窗口
    root = tk.Tk()
    
    # 设置窗口图标（可选）
    try:
        # 如果有图标文件，可以在这里设置
        # root.iconbitmap('icon.ico')
        pass
    except:
        pass
    
    # 创建应用程序
    app = MainWindow(root)
    
    # 运行主循环
    root.mainloop()


if __name__ == "__main__":
    main()
