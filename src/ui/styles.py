"""
现代风格样式模块
提供极简现代风格的UI样式
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, Any


class ModernStyle:
    """现代风格样式管理器"""
    
    # 配色方案 - 深色模式
    DARK_COLORS = {
        'bg': '#1a1a2e',           # 主背景色（深蓝黑）
        'bg_secondary': '#16213e',  # 次要背景色
        'bg_card': '#0f3460',       # 卡片背景色
        'accent': '#e94560',        # 强调色（红色）
        'accent_hover': '#ff6b6b',  # 强调色悬停
        'text': '#ffffff',          # 主文字颜色
        'text_secondary': '#a0a0b0', # 次要文字颜色
        'border': '#2a2a4a',        # 边框颜色
        'success': '#4ade80',       # 成功色
        'warning': '#fbbf24',       # 警告色
        'error': '#ef4444',         # 错误色
    }
    
    # 配色方案 - 浅色模式
    LIGHT_COLORS = {
        'bg': '#f8fafc',           # 主背景色（浅灰白）
        'bg_secondary': '#ffffff',  # 次要背景色
        'bg_card': '#ffffff',       # 卡片背景色
        'accent': '#6366f1',        # 强调色（靛蓝）
        'accent_hover': '#818cf8',  # 强调色悬停
        'text': '#1e293b',          # 主文字颜色
        'text_secondary': '#64748b', # 次要文字颜色
        'border': '#e2e8f0',        # 边框颜色
        'success': '#22c55e',       # 成功色
        'warning': '#f59e0b',       # 警告色
        'error': '#ef4444',         # 错误色
    }
    
    # 字体配置
    FONTS = {
        'title': ('Segoe UI', 16, 'bold'),
        'heading': ('Segoe UI', 12, 'bold'),
        'body': ('Segoe UI', 10),
        'small': ('Segoe UI', 9),
        'mono': ('Consolas', 10),
    }
    
    def __init__(self, root: tk.Tk, theme: str = 'light'):
        """
        初始化样式管理器
        
        Args:
            root: Tk根窗口
            theme: 主题类型 ('light' 或 'dark')
        """
        self.root = root
        self.theme = theme
        self.colors = self.LIGHT_COLORS if theme == 'light' else self.DARK_COLORS
        self.style = ttk.Style(root)
        
        # 应用样式
        self._apply_styles()
    
    def _apply_styles(self):
        """应用所有样式"""
        # 设置主题基础
        self.style.theme_use('clam')
        
        # 配置全局样式
        self._configure_global_styles()
        
        # 配置按钮样式
        self._configure_button_styles()
        
        # 配置输入框样式
        self._configure_entry_styles()
        
        # 配置标签样式
        self._configure_label_styles()
        
        # 配置框架样式
        self._configure_frame_styles()
        
        # 配置Notebook样式
        self._configure_notebook_styles()
        
        # 配置Listbox样式
        self._configure_listbox_styles()
        
        # 配置Treeview样式
        self._configure_treeview_styles()
        
        # 配置滚动条样式
        self._configure_scrollbar_styles()
        
        # 配置根窗口
        self._configure_root()
    
    def _configure_root(self):
        """配置根窗口"""
        self.root.configure(bg=self.colors['bg'])
        
        # 设置窗口圆角（Windows 11）
        try:
            self.root.attributes('-alpha', 0.98)
        except:
            pass
    
    def _configure_global_styles(self):
        """配置全局样式"""
        self.style.configure('.',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['body'],
            borderwidth=0,
            relief='flat'
        )
    
    def _configure_button_styles(self):
        """配置按钮样式"""
        # 主要按钮
        self.style.configure('Accent.TButton',
            background=self.colors['accent'],
            foreground='white',
            font=self.FONTS['body'],
            padding=(16, 8),
            borderwidth=0,
            relief='flat'
        )
        self.style.map('Accent.TButton',
            background=[('active', self.colors['accent_hover']), ('pressed', self.colors['accent'])],
            foreground=[('active', 'white'), ('pressed', 'white')]
        )
        
        # 次要按钮
        self.style.configure('Secondary.TButton',
            background=self.colors['bg_secondary'],
            foreground=self.colors['text'],
            font=self.FONTS['body'],
            padding=(16, 8),
            borderwidth=1,
            relief='solid'
        )
        self.style.map('Secondary.TButton',
            background=[('active', self.colors['border']), ('pressed', self.colors['bg_secondary'])],
            bordercolor=[('focus', self.colors['accent'])]
        )
        
        # 幽灵按钮
        self.style.configure('Ghost.TButton',
            background=self.colors['bg'],
            foreground=self.colors['accent'],
            font=self.FONTS['body'],
            padding=(16, 8),
            borderwidth=0,
            relief='flat'
        )
        self.style.map('Ghost.TButton',
            background=[('active', self.colors['bg_secondary']), ('pressed', self.colors['bg'])],
            foreground=[('active', self.colors['accent_hover'])]
        )
        
        # 小按钮
        self.style.configure('Small.TButton',
            background=self.colors['bg_secondary'],
            foreground=self.colors['text_secondary'],
            font=self.FONTS['small'],
            padding=(8, 4),
            borderwidth=0,
            relief='flat'
        )
        self.style.map('Small.TButton',
            background=[('active', self.colors['border']), ('pressed', self.colors['bg_secondary'])]
        )
    
    def _configure_entry_styles(self):
        """配置输入框样式"""
        self.style.configure('Modern.TEntry',
            fieldbackground=self.colors['bg_secondary'],
            foreground=self.colors['text'],
            insertcolor=self.colors['accent'],
            font=self.FONTS['body'],
            padding=(12, 8),
            borderwidth=1,
            relief='solid'
        )
        self.style.map('Modern.TEntry',
            fieldbackground=[('focus', self.colors['bg_card'])],
            bordercolor=[('focus', self.colors['accent'])]
        )
    
    def _configure_label_styles(self):
        """配置标签样式"""
        # 标题标签
        self.style.configure('Title.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['title'],
            padding=(0, 8)
        )
        
        # 标题标签
        self.style.configure('Heading.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['heading'],
            padding=(0, 4)
        )
        
        # 正文标签
        self.style.configure('Body.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['body']
        )
        
        # 次要标签
        self.style.configure('Secondary.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['text_secondary'],
            font=self.FONTS['small']
        )
        
        # 强调标签
        self.style.configure('Accent.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['accent'],
            font=self.FONTS['body']
        )
        
        # 成功标签
        self.style.configure('Success.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['success'],
            font=self.FONTS['body']
        )
        
        # 警告标签
        self.style.configure('Warning.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['warning'],
            font=self.FONTS['body']
        )
        
        # 错误标签
        self.style.configure('Error.TLabel',
            background=self.colors['bg'],
            foreground=self.colors['error'],
            font=self.FONTS['body']
        )
    
    def _configure_frame_styles(self):
        """配置框架样式"""
        # 主框架
        self.style.configure('Main.TFrame',
            background=self.colors['bg']
        )
        
        # 卡片框架
        self.style.configure('Card.TFrame',
            background=self.colors['bg_card'],
            relief='flat',
            borderwidth=0
        )
        
        # 次要框架
        self.style.configure('Secondary.TFrame',
            background=self.colors['bg_secondary']
        )
        
        # 标签框架
        self.style.configure('TLabelframe',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['heading'],
            relief='flat',
            borderwidth=1
        )
        self.style.configure('TLabelframe.Label',
            background=self.colors['bg'],
            foreground=self.colors['text'],
            font=self.FONTS['heading']
        )
    
    def _configure_notebook_styles(self):
        """配置Notebook样式"""
        self.style.configure('TNotebook',
            background=self.colors['bg'],
            borderwidth=0,
            relief='flat'
        )
        self.style.configure('TNotebook.Tab',
            background=self.colors['bg_secondary'],
            foreground=self.colors['text_secondary'],
            font=self.FONTS['body'],
            padding=(16, 8),
            borderwidth=0
        )
        self.style.map('TNotebook.Tab',
            background=[('selected', self.colors['bg']), ('active', self.colors['bg_card'])],
            foreground=[('selected', self.colors['accent']), ('active', self.colors['text'])],
            expand=[('selected', [0, 0, 0, 2])]
        )
    
    def _configure_listbox_styles(self):
        """配置Listbox样式"""
        # Listbox需要直接配置，不通过ttk
        pass
    
    def _configure_treeview_styles(self):
        """配置Treeview样式"""
        self.style.configure('Treeview',
            background=self.colors['bg_secondary'],
            foreground=self.colors['text'],
            font=self.FONTS['body'],
            rowheight=32,
            fieldbackground=self.colors['bg_secondary'],
            borderwidth=0
        )
        self.style.configure('Treeview.Heading',
            background=self.colors['bg_card'],
            foreground=self.colors['text'],
            font=self.FONTS['heading'],
            relief='flat',
            borderwidth=0
        )
        self.style.map('Treeview',
            background=[('selected', self.colors['accent'])],
            foreground=[('selected', 'white')]
        )
        self.style.map('Treeview.Heading',
            background=[('active', self.colors['border'])]
        )
    
    def _configure_scrollbar_styles(self):
        """配置滚动条样式"""
        self.style.configure('Vertical.TScrollbar',
            background=self.colors['bg_secondary'],
            troughcolor=self.colors['bg'],
            arrowcolor=self.colors['text_secondary'],
            borderwidth=0,
            relief='flat'
        )
        self.style.map('Vertical.TScrollbar',
            background=[('active', self.colors['border'])]
        )
        
        self.style.configure('Horizontal.TScrollbar',
            background=self.colors['bg_secondary'],
            troughcolor=self.colors['bg'],
            arrowcolor=self.colors['text_secondary'],
            borderwidth=0,
            relief='flat'
        )
        self.style.map('Horizontal.TScrollbar',
            background=[('active', self.colors['border'])]
        )
    
    def get_listbox_config(self) -> Dict[str, Any]:
        """获取Listbox配置"""
        return {
            'bg': self.colors['bg_secondary'],
            'fg': self.colors['text'],
            'font': self.FONTS['body'],
            'selectbackground': self.colors['accent'],
            'selectforeground': 'white',
            'relief': 'flat',
            'borderwidth': 0,
            'highlightthickness': 0,
            'activestyle': 'none'
        }
    
    def get_text_config(self) -> Dict[str, Any]:
        """获取Text配置"""
        return {
            'bg': self.colors['bg_secondary'],
            'fg': self.colors['text'],
            'font': self.FONTS['body'],
            'insertbackground': self.colors['accent'],
            'selectbackground': self.colors['accent'],
            'selectforeground': 'white',
            'relief': 'flat',
            'borderwidth': 1,
            'highlightthickness': 0,
            'padx': 12,
            'pady': 8
        }
    
    def get_canvas_config(self) -> Dict[str, Any]:
        """获取Canvas配置"""
        return {
            'bg': self.colors['bg'],
            'highlightthickness': 0,
            'borderwidth': 0
        }
    
    def get_separator_config(self) -> Dict[str, Any]:
        """获取Separator配置"""
        return {
            'background': self.colors['border']
        }
    
    def get_status_config(self) -> Dict[str, Any]:
        """获取状态栏配置"""
        return {
            'background': self.colors['bg_secondary'],
            'foreground': self.colors['text_secondary'],
            'font': self.FONTS['small'],
            'padx': 12,
            'pady': 4
        }
    
    def get_menu_config(self) -> Dict[str, Any]:
        """获取菜单配置"""
        return {
            'bg': self.colors['bg_secondary'],
            'fg': self.colors['text'],
            'font': self.FONTS['body'],
            'activebackground': self.colors['accent'],
            'activeforeground': 'white',
            'relief': 'flat',
            'borderwidth': 0
        }
