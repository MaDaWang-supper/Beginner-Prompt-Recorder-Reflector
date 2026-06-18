"""
系统托盘模块
提供系统托盘图标和菜单功能
"""

import threading
from typing import Callable, Optional
from PIL import Image, ImageDraw
import pystray
from pystray import MenuItem, Icon


def create_icon_image(size: int = 64) -> Image.Image:
    """
    创建托盘图标
    
    Args:
        size: 图标大小
        
    Returns:
        PIL Image对象
    """
    # 创建一个简单的图标
    image = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 绘制一个蓝色圆形背景
    draw.ellipse([4, 4, size-4, size-4], fill=(66, 133, 244, 255))
    
    # 绘制白色的"P"字母
    # 简化：绘制一个白色矩形作为文字背景
    draw.rectangle([size//4, size//4, 3*size//4, 3*size//4], fill=(255, 255, 255, 255))
    
    return image


class TrayManager:
    """系统托盘管理器"""
    
    def __init__(self, app_name: str = "提示词优化工具"):
        """
        初始化系统托盘管理器
        
        Args:
            app_name: 应用程序名称
        """
        self.app_name = app_name
        self.icon: Optional[Icon] = None
        self.on_show: Optional[Callable] = None
        self.on_quit: Optional[Callable] = None
        self.on_new_record: Optional[Callable] = None
        self._thread: Optional[threading.Thread] = None
    
    def set_callbacks(self, on_show: Callable, on_quit: Callable, on_new_record: Callable = None):
        """
        设置回调函数
        
        Args:
            on_show: 显示窗口的回调
            on_quit: 退出应用的回调
            on_new_record: 新建记录的回调
        """
        self.on_show = on_show
        self.on_quit = on_quit
        self.on_new_record = on_new_record
    
    def _create_menu(self) -> pystray.Menu:
        """创建托盘菜单"""
        menu_items = [
            MenuItem("显示主窗口", self._on_show_click, default=True),
            MenuItem("新建记录", self._on_new_record_click),
            pystray.Menu.SEPARATOR,
            MenuItem("退出", self._on_quit_click)
        ]
        return pystray.Menu(*menu_items)
    
    def _on_show_click(self, icon, item):
        """显示窗口点击事件"""
        if self.on_show:
            # 在主线程中执行
            self.on_show()
    
    def _on_new_record_click(self, icon, item):
        """新建记录点击事件"""
        if self.on_new_record:
            self.on_new_record()
    
    def _on_quit_click(self, icon, item):
        """退出点击事件"""
        self.stop()
        if self.on_quit:
            self.on_quit()
    
    def start(self):
        """启动系统托盘"""
        if self.icon is not None:
            return
        
        # 创建图标
        icon_image = create_icon_image()
        
        # 创建系统托盘图标
        self.icon = Icon(
            name=self.app_name,
            icon=icon_image,
            title=self.app_name,
            menu=self._create_menu()
        )
        
        # 在新线程中运行
        self._thread = threading.Thread(target=self.icon.run, daemon=True)
        self._thread.start()
    
    def stop(self):
        """停止系统托盘"""
        if self.icon is not None:
            self.icon.stop()
            self.icon = None
    
    def update_tooltip(self, text: str):
        """
        更新提示文本
        
        Args:
            text: 提示文本
        """
        if self.icon is not None:
            self.icon.title = text
    
    def show_notification(self, title: str, message: str):
        """
        显示通知
        
        Args:
            title: 通知标题
            message: 通知内容
        """
        if self.icon is not None:
            self.icon.notify(message, title)
