"""
开机自启动模块
管理Windows开机自启动设置
"""

import sys
import os
import winreg
from typing import Optional


class AutoStartManager:
    """开机自启动管理器"""
    
    APP_NAME = "PromptOptimizer"
    REGISTRY_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"
    
    def __init__(self):
        """初始化自启动管理器"""
        self._app_path = self._get_app_path()
    
    def _get_app_path(self) -> str:
        """
        获取应用程序路径
        
        Returns:
            应用程序完整路径
        """
        if getattr(sys, 'frozen', False):
            # 打包后的可执行文件
            return f'"{sys.executable}"'
        else:
            # 开发环境，使用pythonw避免显示控制台窗口
            script_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'main.py'))
            python_path = sys.executable.replace('python.exe', 'pythonw.exe')
            if not os.path.exists(python_path):
                python_path = sys.executable
            return f'"{python_path}" "{script_path}"'
    
    def is_enabled(self) -> bool:
        """
        检查是否已启用开机自启动
        
        Returns:
            是否启用
        """
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                self.REGISTRY_PATH,
                0,
                winreg.KEY_READ
            )
            value, _ = winreg.QueryValueEx(key, self.APP_NAME)
            winreg.CloseKey(key)
            return True
        except (WindowsError, FileNotFoundError):
            return False
    
    def enable(self) -> bool:
        """
        启用开机自启动
        
        Returns:
            是否成功
        """
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                self.REGISTRY_PATH,
                0,
                winreg.KEY_WRITE
            )
            winreg.SetValueEx(key, self.APP_NAME, 0, winreg.REG_SZ, self._app_path)
            winreg.CloseKey(key)
            return True
        except WindowsError as e:
            print(f"启用开机自启动失败: {e}")
            return False
    
    def disable(self) -> bool:
        """
        禁用开机自启动
        
        Returns:
            是否成功
        """
        try:
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                self.REGISTRY_PATH,
                0,
                winreg.KEY_WRITE
            )
            try:
                winreg.DeleteValue(key, self.APP_NAME)
            except FileNotFoundError:
                pass  # 不存在则忽略
            winreg.CloseKey(key)
            return True
        except WindowsError as e:
            print(f"禁用开机自启动失败: {e}")
            return False
    
    def toggle(self) -> bool:
        """
        切换开机自启动状态
        
        Returns:
            切换后的状态（True=启用, False=禁用）
        """
        if self.is_enabled():
            self.disable()
            return False
        else:
            self.enable()
            return True
    
    def get_status_text(self) -> str:
        """
        获取状态文本
        
        Returns:
            状态描述
        """
        if self.is_enabled():
            return "已启用"
        else:
            return "未启用"
