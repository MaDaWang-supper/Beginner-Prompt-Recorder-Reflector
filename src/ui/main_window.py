"""
主窗口模块
创建应用程序的主窗口界面
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from typing import Optional

from ..data.models import PromptRecord
from ..data.storage import Storage
from ..data.template_storage import TemplateStorage, PromptTemplate
from ..utils.helpers import get_data_dir, format_template, copy_to_clipboard
from ..utils.autostart import AutoStartManager
from ..utils.tray import TrayManager
from .styles import ModernStyle


class MainWindow:
    """主窗口类"""
    
    def __init__(self, root: tk.Tk):
        """
        初始化主窗口
        
        Args:
            root: Tk根窗口
        """
        self.root = root
        self.root.title("提示词优化记录工具")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 600)
        
        # 初始化样式
        self.style_manager = ModernStyle(root, theme='light')
        
        # 初始化存储
        self.storage = Storage(get_data_dir())
        self.template_storage = TemplateStorage(get_data_dir())
        
        # 当前记录
        self.current_record: Optional[PromptRecord] = None
        
        # 初始化管理器
        self.autostart_manager = AutoStartManager()
        self.tray_manager = TrayManager()
        
        # 设置托盘回调
        self.tray_manager.set_callbacks(
            on_show=self._show_window,
            on_quit=self._quit_app,
            on_new_record=self._new_record
        )
        
        # 缓存通用配置
        self.text_config = self.style_manager.get_text_config()
        
        # 创建界面
        self._create_menu()
        self._create_main_layout()
        self._create_status_bar()
        
        # 加载记录列表
        self._load_record_list()
        
        # 绑定快捷键
        self._bind_shortcuts()
        
        # 绑定窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self._on_window_close)
        
        # 启动系统托盘
        self.tray_manager.start()
    
    def _create_menu(self):
        """创建菜单栏"""
        menu_config = self.style_manager.get_menu_config()
        menubar = tk.Menu(self.root, **menu_config)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0, **menu_config)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="新建记录", command=self._new_record, accelerator="Ctrl+N")
        file_menu.add_command(label="保存记录", command=self._save_record, accelerator="Ctrl+S")
        file_menu.add_separator()
        file_menu.add_command(label="导出JSON", command=lambda: self._export_records("json"))
        file_menu.add_command(label="导出CSV", command=lambda: self._export_records("csv"))
        file_menu.add_command(label="导出Markdown", command=lambda: self._export_records("markdown"))
        file_menu.add_separator()
        file_menu.add_command(label="最小化到托盘", command=self._hide_to_tray)
        file_menu.add_command(label="退出", command=self._quit_app)
        
        # 编辑菜单
        edit_menu = tk.Menu(menubar, tearoff=0, **menu_config)
        menubar.add_cascade(label="编辑", menu=edit_menu)
        edit_menu.add_command(label="清空当前", command=self._clear_current)
        edit_menu.add_command(label="删除记录", command=self._delete_record)
        edit_menu.add_separator()
        edit_menu.add_command(label="复制提示词", command=self._copy_prompt, accelerator="Ctrl+P")
        edit_menu.add_command(label="复制结果", command=self._copy_result, accelerator="Ctrl+R")
        
        # 设置菜单
        settings_menu = tk.Menu(menubar, tearoff=0, **menu_config)
        menubar.add_cascade(label="设置", menu=settings_menu)
        self.autostart_var = tk.BooleanVar(value=self.autostart_manager.is_enabled())
        settings_menu.add_checkbutton(label="开机自启动", variable=self.autostart_var, command=self._toggle_autostart)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0, **menu_config)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self._show_about)
        help_menu.add_command(label="使用说明", command=self._show_help)
    
    def _create_main_layout(self):
        """创建主布局"""
        # 主框架
        main_frame = ttk.Frame(self.root, style='Main.TFrame')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)
        
        # 左侧：记录列表
        left_frame = ttk.Frame(main_frame, style='Card.TFrame', width=280)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))
        left_frame.pack_propagate(False)
        
        # 左侧标题
        ttk.Label(left_frame, text="记录列表", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 8))
        
        # 搜索框
        search_frame = ttk.Frame(left_frame, style='Card.TFrame')
        search_frame.pack(fill=tk.X, padx=16, pady=(0, 12))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, style='Modern.TEntry')
        search_entry.pack(fill=tk.X)
        # 添加占位符效果
        self._placeholder_text = "搜索记录..."
        self._search_placeholder = True
        search_entry.insert(0, self._placeholder_text)
        search_entry.configure(foreground=self.style_manager.colors['text_secondary'])
        search_entry.bind('<FocusIn>', lambda e: self._on_search_focus_in(search_entry))
        search_entry.bind('<FocusOut>', lambda e: self._on_search_focus_out(search_entry))
        
        # 记录列表
        list_frame = ttk.Frame(left_frame, style='Card.TFrame')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 12))
        
        listbox_config = self.style_manager.get_listbox_config()
        self.record_listbox = tk.Listbox(list_frame, **listbox_config)
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.record_listbox.yview, style='Vertical.TScrollbar')
        self.record_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.record_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.record_listbox.bind('<<ListboxSelect>>', self._on_record_select)
        
        # 列表按钮
        list_btn_frame = ttk.Frame(left_frame, style='Card.TFrame')
        list_btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Button(list_btn_frame, text="新建", command=self._new_record, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 8), fill=tk.X, expand=True)
        ttk.Button(list_btn_frame, text="删除", command=self._delete_record, style='Secondary.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(list_btn_frame, text="刷新", command=self._load_record_list, style='Small.TButton').pack(side=tk.LEFT)
        
        # 右侧：编辑区域
        right_frame = ttk.Frame(main_frame, style='Card.TFrame')
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # 创建Notebook（标签页）
        self.notebook = ttk.Notebook(right_frame, style='TNotebook')
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)
        
        # 标签页1：提示词编辑
        self._create_prompt_tab()
        
        # 标签页2：提问模板
        self._create_template_tab()
        
        # 标签页3：模板管理
        self._create_template_manage_tab()
        
        # 标签页4：设置
        self._create_settings_tab()
    
    def _on_search_focus_in(self, entry):
        """搜索框获得焦点"""
        if self._search_placeholder:
            self._search_placeholder = False
            entry.delete(0, tk.END)
            entry.configure(foreground=self.style_manager.colors['text'])
            # 绑定搜索事件
            self.search_var.trace('w', lambda *args: self._on_search())
    
    def _on_search_focus_out(self, entry):
        """搜索框失去焦点"""
        if not entry.get():
            self._search_placeholder = True
            entry.insert(0, self._placeholder_text)
            entry.configure(foreground=self.style_manager.colors['text_secondary'])
    
    def _create_prompt_tab(self):
        """创建提示词编辑标签页"""
        prompt_frame = ttk.Frame(self.notebook, style='Card.TFrame')
        self.notebook.add(prompt_frame, text="  提示词编辑  ")
        
        # 原始提示词
        ttk.Label(prompt_frame, text="原始提示词", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 4))
        ttk.Label(prompt_frame, text="输入您最初的提示词", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 8))
        
        self.original_text = tk.Text(prompt_frame, height=6, **self.text_config)
        self.original_text.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        # 改进后结果
        ttk.Label(prompt_frame, text="改进后结果", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 4))
        ttk.Label(prompt_frame, text="输入经过优化后的提示词", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 8))
        
        self.improved_text = tk.Text(prompt_frame, height=6, **self.text_config)
        self.improved_text.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        # 反思内容
        ttk.Label(prompt_frame, text="反思内容", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 4))
        ttk.Label(prompt_frame, text="填写您的反思和总结", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 8))
        
        self.reflection_text = tk.Text(prompt_frame, height=6, **self.text_config)
        self.reflection_text.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        # 按钮框架
        btn_frame = ttk.Frame(prompt_frame, style='Card.TFrame')
        btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Button(btn_frame, text="保存记录", command=self._save_record, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="清空当前", command=self._clear_current, style='Secondary.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="复制提示词", command=self._copy_prompt, style='Ghost.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="复制结果", command=self._copy_result, style='Ghost.TButton').pack(side=tk.LEFT)
    
    def _create_template_tab(self):
        """创建提问模板标签页"""
        template_frame = ttk.Frame(self.notebook, style='Card.TFrame')
        self.notebook.add(template_frame, text="  提问模板  ")
        
        # 创建画布和滚动条
        canvas_config = self.style_manager.get_canvas_config()
        canvas = tk.Canvas(template_frame, **canvas_config)
        scrollbar = ttk.Scrollbar(template_frame, orient="vertical", command=canvas.yview, style='Vertical.TScrollbar')
        self.template_scrollable_frame = ttk.Frame(canvas, style='Card.TFrame')
        
        self.template_scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.template_scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # 绑定鼠标滚轮
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # 顶部标题和按钮
        top_frame = ttk.Frame(self.template_scrollable_frame, style='Card.TFrame')
        top_frame.pack(fill=tk.X, padx=16, pady=(16, 12))
        
        ttk.Label(top_frame, text="选择模板，复制后发给豆包", style='Heading.TLabel').pack(side=tk.LEFT)
        ttk.Button(top_frame, text="刷新模板", command=self._refresh_template_list, style='Small.TButton').pack(side=tk.RIGHT)
        
        # 模板列表容器
        self.template_list_frame = ttk.Frame(self.template_scrollable_frame, style='Card.TFrame')
        self.template_list_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        # 分隔线
        separator_config = self.style_manager.get_separator_config()
        separator = tk.Frame(self.template_scrollable_frame, height=1, **separator_config)
        separator.pack(fill=tk.X, padx=16, pady=16)
        
        # 自定义模板区域
        ttk.Label(self.template_scrollable_frame, text="自定义模板", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 4))
        ttk.Label(self.template_scrollable_frame, text="输入您的自定义模板", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 8))
        
        self.custom_template_text = tk.Text(self.template_scrollable_frame, height=4, **self.text_config)
        self.custom_template_text.pack(fill=tk.X, padx=16, pady=(0, 12))
        
        custom_btn_frame = ttk.Frame(self.template_scrollable_frame, style='Card.TFrame')
        custom_btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Button(custom_btn_frame, text="复制自定义模板", command=self._copy_custom_template, style='Secondary.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(custom_btn_frame, text="复制提示词+模板", command=self._copy_prompt_with_template, style='Accent.TButton').pack(side=tk.LEFT)
        
        # 布局画布和滚动条
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # 加载模板列表
        self._refresh_template_list()
    
    def _refresh_template_list(self):
        """刷新模板列表"""
        # 清空现有模板列表
        for widget in self.template_list_frame.winfo_children():
            widget.destroy()
        
        # 从存储加载模板
        templates = self.template_storage.get_all_templates()
        
        for i, template in enumerate(templates):
            # 模板卡片
            card_frame = ttk.Frame(self.template_list_frame, style='Secondary.TFrame')
            card_frame.pack(fill=tk.X, pady=(0, 8))
            
            # 模板名称和标签
            name_frame = ttk.Frame(card_frame, style='Secondary.TFrame')
            name_frame.pack(fill=tk.X, padx=12, pady=(12, 4))
            
            ttk.Label(name_frame, text=template.name, style='Heading.TLabel').pack(side=tk.LEFT)
            
            if template.is_default:
                ttk.Label(name_frame, text="默认", style='Secondary.TLabel').pack(side=tk.LEFT, padx=(8, 0))
            
            # 模板内容
            content_frame = ttk.Frame(card_frame, style='Secondary.TFrame')
            content_frame.pack(fill=tk.X, padx=12, pady=(0, 8))
            
            content_label = ttk.Label(content_frame, text=template.template, style='Body.TLabel', wraplength=500)
            content_label.pack(anchor=tk.W)
            
            # 按钮
            btn_frame = ttk.Frame(card_frame, style='Secondary.TFrame')
            btn_frame.pack(fill=tk.X, padx=12, pady=(0, 12))
            
            ttk.Button(btn_frame, text="复制", command=lambda t=template.template: self._copy_template(t), style='Small.TButton').pack(side=tk.LEFT, padx=(0, 8))
            ttk.Button(btn_frame, text="编辑", command=lambda t=template: self._edit_template_dialog(t), style='Small.TButton').pack(side=tk.LEFT, padx=(0, 8))
            
            if not template.is_default:
                ttk.Button(btn_frame, text="删除", command=lambda t=template: self._delete_template(t), style='Small.TButton').pack(side=tk.LEFT)
    
    def _create_template_manage_tab(self):
        """创建模板管理标签页"""
        manage_frame = ttk.Frame(self.notebook, style='Card.TFrame')
        self.notebook.add(manage_frame, text="  模板管理  ")
        
        # 添加新模板区域
        add_frame = ttk.Frame(manage_frame, style='Secondary.TFrame')
        add_frame.pack(fill=tk.X, padx=16, pady=16)
        
        ttk.Label(add_frame, text="添加新模板", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 4))
        ttk.Label(add_frame, text="创建您自己的提问模板", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 12))
        
        # 模板名称
        name_frame = ttk.Frame(add_frame, style='Secondary.TFrame')
        name_frame.pack(fill=tk.X, padx=16, pady=(0, 8))
        
        ttk.Label(name_frame, text="模板名称", style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
        self.new_template_name = ttk.Entry(name_frame, style='Modern.TEntry')
        self.new_template_name.pack(fill=tk.X)
        
        # 模板内容
        content_frame = ttk.Frame(add_frame, style='Secondary.TFrame')
        content_frame.pack(fill=tk.X, padx=16, pady=(0, 12))
        
        ttk.Label(content_frame, text="模板内容", style='Body.TLabel').pack(anchor=tk.W, pady=(0, 4))
        self.new_template_text = tk.Text(content_frame, height=4, **self.text_config)
        self.new_template_text.pack(fill=tk.X)
        
        # 添加按钮
        btn_frame = ttk.Frame(add_frame, style='Secondary.TFrame')
        btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Button(btn_frame, text="添加模板", command=self._add_new_template, style='Accent.TButton').pack(anchor=tk.W)
        
        # 模板列表区域
        list_frame = ttk.Frame(manage_frame, style='Secondary.TFrame')
        list_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 16))
        
        ttk.Label(list_frame, text="现有模板", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 12))
        
        # 创建Treeview显示模板列表
        columns = ("name", "type", "content")
        self.template_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=10, style='Treeview')
        
        self.template_tree.heading("name", text="模板名称")
        self.template_tree.heading("type", text="类型")
        self.template_tree.heading("content", text="模板内容")
        
        self.template_tree.column("name", width=150)
        self.template_tree.column("type", width=80)
        self.template_tree.column("content", width=400)
        
        # 滚动条
        tree_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.template_tree.yview, style='Vertical.TScrollbar')
        self.template_tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.template_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(16, 0), pady=(0, 16))
        tree_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 16), pady=(0, 16))
        
        # 绑定双击事件
        self.template_tree.bind("<Double-1>", self._on_template_double_click)
        
        # 按钮框架
        btn_frame = ttk.Frame(manage_frame, style='Card.TFrame')
        btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Button(btn_frame, text="编辑选中", command=self._edit_selected_template, style='Secondary.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="删除选中", command=self._delete_selected_template, style='Secondary.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="重置为默认", command=self._reset_templates, style='Ghost.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="刷新列表", command=self._refresh_template_tree, style='Small.TButton').pack(side=tk.LEFT)
        
        # 加载模板列表
        self._refresh_template_tree()
    
    def _refresh_template_tree(self):
        """刷新模板树形列表"""
        # 清空现有项目
        for item in self.template_tree.get_children():
            self.template_tree.delete(item)
        
        # 加载模板
        templates = self.template_storage.get_all_templates()
        
        for template in templates:
            type_text = "默认" if template.is_default else "自定义"
            # 截断内容以适应显示
            content_preview = template.template[:50] + "..." if len(template.template) > 50 else template.template
            
            self.template_tree.insert("", tk.END, iid=template.id, values=(
                template.name,
                type_text,
                content_preview
            ))
    
    def _add_new_template(self):
        """添加新模板"""
        name = self.new_template_name.get().strip()
        text = self.new_template_text.get('1.0', tk.END).strip()
        
        if not name:
            messagebox.showwarning("警告", "请输入模板名称")
            return
        
        if not text:
            messagebox.showwarning("警告", "请输入模板内容")
            return
        
        # 添加模板
        self.template_storage.add_template(name, text)
        
        # 清空输入框
        self.new_template_name.delete(0, tk.END)
        self.new_template_text.delete('1.0', tk.END)
        
        # 刷新列表
        self._refresh_template_tree()
        self._refresh_template_list()
        
        messagebox.showinfo("成功", f"模板 '{name}' 已添加")
    
    def _edit_template_dialog(self, template: PromptTemplate):
        """编辑模板对话框"""
        dialog = tk.Toplevel(self.root)
        dialog.title("编辑模板")
        dialog.geometry("500x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # 设置对话框样式
        dialog.configure(bg=self.style_manager.colors['bg'])
        
        # 模板名称
        ttk.Label(dialog, text="模板名称", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 4))
        name_entry = ttk.Entry(dialog, style='Modern.TEntry')
        name_entry.pack(fill=tk.X, padx=16, pady=(0, 12))
        name_entry.insert(0, template.name)
        
        # 模板内容
        ttk.Label(dialog, text="模板内容", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 4))
        text_widget = tk.Text(dialog, height=8, **self.text_config)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=16, pady=(0, 12))
        text_widget.insert('1.0', template.template)
        
        # 按钮
        btn_frame = ttk.Frame(dialog, style='Card.TFrame')
        btn_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        def save():
            new_name = name_entry.get().strip()
            new_text = text_widget.get('1.0', tk.END).strip()
            
            if not new_name:
                messagebox.showwarning("警告", "请输入模板名称", parent=dialog)
                return
            
            if not new_text:
                messagebox.showwarning("警告", "请输入模板内容", parent=dialog)
                return
            
            self.template_storage.update_template(template.id, name=new_name, template_text=new_text)
            
            # 刷新列表
            self._refresh_template_tree()
            self._refresh_template_list()
            
            dialog.destroy()
            messagebox.showinfo("成功", "模板已更新")
        
        ttk.Button(btn_frame, text="保存", command=save, style='Accent.TButton').pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(btn_frame, text="取消", command=dialog.destroy, style='Secondary.TButton').pack(side=tk.LEFT)
    
    def _edit_selected_template(self):
        """编辑选中的模板"""
        selected = self.template_tree.selection()
        if not selected:
            messagebox.showwarning("警告", "请先选择要编辑的模板")
            return
        
        template_id = selected[0]
        template = self.template_storage.get_template_by_id(template_id)
        
        if template:
            self._edit_template_dialog(template)
    
    def _delete_template(self, template: PromptTemplate):
        """删除模板"""
        if template.is_default:
            messagebox.showwarning("警告", "不能删除默认模板")
            return
        
        if messagebox.askyesno("确认", f"确定要删除模板 '{template.name}' 吗？"):
            self.template_storage.delete_template(template.id)
            
            # 刷新列表
            self._refresh_template_tree()
            self._refresh_template_list()
            
            messagebox.showinfo("成功", "模板已删除")
    
    def _delete_selected_template(self):
        """删除选中的模板"""
        selected = self.template_tree.selection()
        if not selected:
            messagebox.showwarning("警告", "请先选择要删除的模板")
            return
        
        template_id = selected[0]
        template = self.template_storage.get_template_by_id(template_id)
        
        if template:
            self._delete_template(template)
    
    def _reset_templates(self):
        """重置为默认模板"""
        if messagebox.askyesno("确认", "确定要重置为默认模板吗？这将删除所有自定义模板。"):
            self.template_storage.reset_to_defaults()
            
            # 刷新列表
            self._refresh_template_tree()
            self._refresh_template_list()
            
            messagebox.showinfo("成功", "已重置为默认模板")
    
    def _on_template_double_click(self, event):
        """模板双击事件"""
        self._edit_selected_template()
    
    def _create_settings_tab(self):
        """创建设置标签页"""
        settings_frame = ttk.Frame(self.notebook, style='Card.TFrame')
        self.notebook.add(settings_frame, text="  设置  ")
        
        # 开机自启动设置
        autostart_frame = ttk.Frame(settings_frame, style='Secondary.TFrame')
        autostart_frame.pack(fill=tk.X, padx=16, pady=16)
        
        ttk.Label(autostart_frame, text="开机自启动", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 4))
        ttk.Label(autostart_frame, text="启用后，软件将在Windows启动时自动运行", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 12))
        
        # 状态显示
        status_frame = ttk.Frame(autostart_frame, style='Secondary.TFrame')
        status_frame.pack(fill=tk.X, padx=16, pady=(0, 12))
        
        ttk.Label(status_frame, text="当前状态:", style='Body.TLabel').pack(side=tk.LEFT)
        self.autostart_status_label = ttk.Label(status_frame, text="", style='Body.TLabel')
        self.autostart_status_label.pack(side=tk.LEFT, padx=(8, 0))
        
        # 切换按钮
        self.autostart_toggle_btn = ttk.Button(autostart_frame, text="", command=self._toggle_autostart_from_settings, style='Accent.TButton')
        self.autostart_toggle_btn.pack(padx=16, pady=(0, 16))
        
        # 系统托盘设置
        tray_frame = ttk.Frame(settings_frame, style='Secondary.TFrame')
        tray_frame.pack(fill=tk.X, padx=16, pady=(0, 16))
        
        ttk.Label(tray_frame, text="系统托盘", style='Heading.TLabel').pack(anchor=tk.W, padx=16, pady=(16, 4))
        ttk.Label(tray_frame, text="关闭窗口时最小化到系统托盘", style='Body.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 4))
        ttk.Label(tray_frame, text="双击托盘图标可恢复窗口", style='Secondary.TLabel').pack(anchor=tk.W, padx=16, pady=(0, 16))
        
        # 更新自启动状态显示
        self._update_autostart_status()
    
    def _update_autostart_status(self):
        """更新自启动状态显示"""
        is_enabled = self.autostart_manager.is_enabled()
        if is_enabled:
            self.autostart_status_label.config(text="已启用", style='Success.TLabel')
            self.autostart_toggle_btn.config(text="禁用开机自启动")
        else:
            self.autostart_status_label.config(text="未启用", style='Error.TLabel')
            self.autostart_toggle_btn.config(text="启用开机自启动")
        
        # 同步菜单中的复选框
        self.autostart_var.set(is_enabled)
    
    def _toggle_autostart(self):
        """切换开机自启动（从菜单）"""
        new_state = self.autostart_manager.toggle()
        self._update_autostart_status()
        if new_state:
            messagebox.showinfo("成功", "已启用开机自启动")
        else:
            messagebox.showinfo("成功", "已禁用开机自启动")
    
    def _toggle_autostart_from_settings(self):
        """切换开机自启动（从设置页面）"""
        new_state = self.autostart_manager.toggle()
        self._update_autostart_status()
        if new_state:
            messagebox.showinfo("成功", "已启用开机自启动")
        else:
            messagebox.showinfo("成功", "已禁用开机自启动")
    
    def _create_status_bar(self):
        """创建状态栏"""
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        
        status_config = self.style_manager.get_status_config()
        status_bar = tk.Label(self.root, textvariable=self.status_var, **status_config)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def _bind_shortcuts(self):
        """绑定快捷键"""
        self.root.bind('<Control-n>', lambda e: self._new_record())
        self.root.bind('<Control-s>', lambda e: self._save_record())
        self.root.bind('<Control-p>', lambda e: self._copy_prompt())
        self.root.bind('<Control-r>', lambda e: self._copy_result())
    
    def _load_record_list(self):
        """加载记录列表"""
        self.record_listbox.delete(0, tk.END)
        
        keyword = self.search_var.get().strip()
        if keyword and keyword != self._placeholder_text:
            records = self.storage.search_records(keyword)
        else:
            records = self.storage.get_all_records()
        
        # 按更新时间倒序排列
        records.sort(key=lambda r: r.updated_at, reverse=True)
        
        self.records_cache = records
        
        for record in records:
            summary = record.get_summary(30)
            self.record_listbox.insert(tk.END, summary)
        
        self.status_var.set(f"共 {len(records)} 条记录")
    
    def _on_search(self):
        """搜索事件处理"""
        self._load_record_list()
    
    def _on_record_select(self, event):
        """记录选择事件处理"""
        selection = self.record_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        if index < len(self.records_cache):
            self.current_record = self.records_cache[index]
            self._display_record(self.current_record)
    
    def _display_record(self, record: PromptRecord):
        """显示记录内容"""
        # 清空文本框
        self.original_text.delete('1.0', tk.END)
        self.improved_text.delete('1.0', tk.END)
        self.reflection_text.delete('1.0', tk.END)
        
        # 插入内容
        self.original_text.insert('1.0', record.original_prompt)
        self.improved_text.insert('1.0', record.improved_result)
        self.reflection_text.insert('1.0', record.reflection)
        
        self.status_var.set(f"当前记录: {record.get_summary(20)}")
    
    def _new_record(self):
        """新建记录"""
        self.current_record = None
        
        # 清空文本框
        self.original_text.delete('1.0', tk.END)
        self.improved_text.delete('1.0', tk.END)
        self.reflection_text.delete('1.0', tk.END)
        
        # 取消列表选择
        self.record_listbox.selection_clear(0, tk.END)
        
        self.status_var.set("新建记录")
    
    def _save_record(self):
        """保存记录"""
        original = self.original_text.get('1.0', tk.END).strip()
        improved = self.improved_text.get('1.0', tk.END).strip()
        reflection = self.reflection_text.get('1.0', tk.END).strip()
        
        # 验证输入
        if not original and not improved and not reflection:
            messagebox.showwarning("警告", "请至少填写一项内容")
            return
        
        # 创建或更新记录
        if self.current_record:
            self.current_record.update(
                original_prompt=original,
                improved_result=improved,
                reflection=reflection
            )
        else:
            self.current_record = PromptRecord(
                original_prompt=original,
                improved_result=improved,
                reflection=reflection
            )
        
        # 保存到存储
        if self.storage.save_record(self.current_record):
            self.status_var.set("记录已保存")
            self._load_record_list()
            messagebox.showinfo("成功", "记录已保存")
        else:
            messagebox.showerror("错误", "保存记录失败")
    
    def _clear_current(self):
        """清空当前内容"""
        self.original_text.delete('1.0', tk.END)
        self.improved_text.delete('1.0', tk.END)
        self.reflection_text.delete('1.0', tk.END)
        
        self.status_var.set("已清空")
    
    def _delete_record(self):
        """删除记录"""
        if not self.current_record:
            messagebox.showwarning("警告", "请先选择要删除的记录")
            return
        
        if messagebox.askyesno("确认", "确定要删除这条记录吗？"):
            if self.storage.delete_record(self.current_record.id):
                self.current_record = None
                self._new_record()
                self._load_record_list()
                self.status_var.set("记录已删除")
                messagebox.showinfo("成功", "记录已删除")
            else:
                messagebox.showerror("错误", "删除记录失败")
    
    def _copy_prompt(self):
        """复制提示词"""
        prompt = self.original_text.get('1.0', tk.END).strip()
        if prompt:
            copy_to_clipboard(prompt)
            self.status_var.set("提示词已复制到剪贴板")
        else:
            messagebox.showwarning("警告", "没有可复制的提示词")
    
    def _copy_result(self):
        """复制结果"""
        result = self.improved_text.get('1.0', tk.END).strip()
        if result:
            copy_to_clipboard(result)
            self.status_var.set("结果已复制到剪贴板")
        else:
            messagebox.showwarning("警告", "没有可复制的结果")
    
    def _copy_template(self, template: str):
        """复制模板"""
        copy_to_clipboard(template)
        self.status_var.set("模板已复制到剪贴板")
    
    def _copy_custom_template(self):
        """复制自定义模板"""
        template = self.custom_template_text.get('1.0', tk.END).strip()
        if template:
            copy_to_clipboard(template)
            self.status_var.set("自定义模板已复制到剪贴板")
        else:
            messagebox.showwarning("警告", "请先输入自定义模板")
    
    def _copy_prompt_with_template(self):
        """复制提示词+模板"""
        prompt = self.original_text.get('1.0', tk.END).strip()
        template = self.custom_template_text.get('1.0', tk.END).strip()
        
        if not prompt:
            messagebox.showwarning("警告", "没有可复制的提示词")
            return
        
        if not template:
            messagebox.showwarning("警告", "请先输入模板")
            return
        
        combined = format_template(template, prompt)
        copy_to_clipboard(combined)
        self.status_var.set("提示词+模板已复制到剪贴板")
    
    def _export_records(self, format: str):
        """导出记录"""
        from tkinter import filedialog
        
        filetypes = {
            "json": [("JSON文件", "*.json")],
            "csv": [("CSV文件", "*.csv")],
            "markdown": [("Markdown文件", "*.md")]
        }
        
        filename = filedialog.asksaveasfilename(
            title="导出记录",
            filetypes=filetypes.get(format, [("所有文件", "*.*")]),
            defaultextension=f".{format}"
        )
        
        if filename:
            if self.storage.export_records(filename, format):
                self.status_var.set(f"记录已导出到: {filename}")
                messagebox.showinfo("成功", f"记录已导出到:\n{filename}")
            else:
                messagebox.showerror("错误", "导出记录失败")
    
    def _show_about(self):
        """显示关于信息"""
        messagebox.showinfo("关于", "提示词优化记录工具\n\n版本: 1.3.0\n\n用于记录和优化AI提示词的桌面应用程序\n\n更新: 极简现代风格界面")
    
    def _show_help(self):
        """显示帮助信息"""
        help_text = """使用说明:

1. 新建记录: 点击"新建"按钮或按Ctrl+N
2. 填写内容: 在"原始提示词"、"改进后结果"、"反思内容"中填写内容
3. 保存记录: 点击"保存记录"按钮或按Ctrl+S
4. 查看记录: 在左侧列表中点击记录
5. 复制内容: 使用"复制提示词"或"复制结果"按钮
6. 使用模板: 在"提问模板"标签页中选择模板并复制
7. 搜索记录: 在搜索框中输入关键词
8. 导出记录: 使用"文件"菜单中的导出功能

快捷键:
- Ctrl+N: 新建记录
- Ctrl+S: 保存记录
- Ctrl+P: 复制提示词
- Ctrl+R: 复制结果

模板管理:
- 在"模板管理"标签页中添加、编辑、删除模板
- 双击模板可快速编辑
- 默认模板不可删除

系统托盘:
- 关闭窗口时会最小化到系统托盘
- 双击托盘图标可恢复窗口
- 右键托盘图标可快速操作

开机自启动:
- 在"设置"标签页中启用/禁用"""
        
        messagebox.showinfo("使用说明", help_text)
    
    def _on_window_close(self):
        """窗口关闭事件处理"""
        # 最小化到托盘而不是退出
        self._hide_to_tray()
    
    def _hide_to_tray(self):
        """隐藏到系统托盘"""
        self.root.withdraw()
        self.status_var.set("已最小化到系统托盘")
        self.tray_manager.show_notification("提示词优化工具", "程序已最小化到系统托盘")
    
    def _show_window(self):
        """显示窗口"""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
    
    def _quit_app(self):
        """退出应用程序"""
        self.tray_manager.stop()
        self.root.quit()
        self.root.destroy()
