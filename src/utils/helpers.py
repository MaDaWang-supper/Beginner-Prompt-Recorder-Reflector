"""
工具函数模块
提供通用的辅助功能
"""

import os
import sys
from datetime import datetime
from typing import Optional


def get_app_dir() -> str:
    """
    获取应用程序目录
    
    Returns:
        应用程序目录路径
    """
    if getattr(sys, 'frozen', False):
        # 打包后的可执行文件
        return os.path.dirname(sys.executable)
    else:
        # 开发环境
        return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def get_data_dir() -> str:
    """
    获取数据目录
    
    Returns:
        数据目录路径
    """
    app_dir = get_app_dir()
    data_dir = os.path.join(app_dir, "data")
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    return data_dir


def format_datetime(iso_string: str, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    格式化ISO时间字符串
    
    Args:
        iso_string: ISO格式的时间字符串
        format: 输出格式
        
    Returns:
        格式化后的时间字符串
    """
    try:
        dt = datetime.fromisoformat(iso_string)
        return dt.strftime(format)
    except (ValueError, TypeError):
        return iso_string


def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """
    截断文本
    
    Args:
        text: 原始文本
        max_length: 最大长度
        suffix: 后缀
        
    Returns:
        截断后的文本
    """
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length] + suffix


def copy_to_clipboard(text: str) -> bool:
    """
    复制文本到剪贴板
    
    Args:
        text: 要复制的文本
        
    Returns:
        是否复制成功
    """
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        root.after(100, root.destroy)
        return True
    except Exception as e:
        print(f"复制到剪贴板失败: {e}")
        return False


def validate_prompt(prompt: str) -> tuple[bool, str]:
    """
    验证提示词
    
    Args:
        prompt: 提示词文本
        
    Returns:
        (是否有效, 错误信息)
    """
    if not prompt or not prompt.strip():
        return False, "提示词不能为空"
    
    if len(prompt.strip()) < 5:
        return False, "提示词太短，至少需要5个字符"
    
    return True, ""


def get_file_size(file_path: str) -> str:
    """
    获取文件大小的可读格式
    
    Args:
        file_path: 文件路径
        
    Returns:
        文件大小字符串
    """
    try:
        size = os.path.getsize(file_path)
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024
        return f"{size:.2f} TB"
    except OSError:
        return "未知"


def create_backup(file_path: str) -> Optional[str]:
    """
    创建文件备份
    
    Args:
        file_path: 文件路径
        
    Returns:
        备份文件路径，失败返回None
    """
    try:
        if not os.path.exists(file_path):
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{file_path}.{timestamp}.bak"
        
        import shutil
        shutil.copy2(file_path, backup_path)
        
        return backup_path
    except Exception as e:
        print(f"创建备份失败: {e}")
        return None


def restore_backup(backup_path: str, target_path: str) -> bool:
    """
    恢复备份文件
    
    Args:
        backup_path: 备份文件路径
        target_path: 目标文件路径
        
    Returns:
        是否恢复成功
    """
    try:
        if not os.path.exists(backup_path):
            return False
        
        import shutil
        shutil.copy2(backup_path, target_path)
        
        return True
    except Exception as e:
        print(f"恢复备份失败: {e}")
        return False


def get_prompt_templates() -> list[dict]:
    """
    获取预设的提示词模板
    
    Returns:
        模板列表
    """
    return [
        {
            "name": "基础完善",
            "template": "这段提示词，有什么不足，专业术语或其他语言描述，帮我完善他"
        },
        {
            "name": "优缺点分析",
            "template": "请分析这段提示词的优缺点，并提供改进建议"
        },
        {
            "name": "优化建议",
            "template": "这段提示词在哪些方面可以优化？请提供具体建议"
        },
        {
            "name": "专业重写",
            "template": "请用更专业的术语重写这段提示词"
        },
        {
            "name": "逻辑优化",
            "template": "这段提示词的逻辑是否清晰？如何改进？"
        },
        {
            "name": "指令明确化",
            "template": "这段提示词的指令是否明确？如何使指令更清晰？"
        }
    ]


def format_template(template: str, prompt: str) -> str:
    """
    格式化模板
    
    Args:
        template: 模板文本
        prompt: 提示词文本
        
    Returns:
        格式化后的文本
    """
    return f"{template}\n\n{prompt}"
