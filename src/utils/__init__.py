"""
工具模块
包含通用的辅助功能
"""

from .helpers import (
    get_app_dir,
    get_data_dir,
    format_datetime,
    truncate_text,
    copy_to_clipboard,
    validate_prompt,
    get_file_size,
    create_backup,
    restore_backup,
    get_prompt_templates,
    format_template
)

from .autostart import AutoStartManager
from .tray import TrayManager

__all__ = [
    'get_app_dir',
    'get_data_dir',
    'format_datetime',
    'truncate_text',
    'copy_to_clipboard',
    'validate_prompt',
    'get_file_size',
    'create_backup',
    'restore_backup',
    'get_prompt_templates',
    'format_template',
    'AutoStartManager',
    'TrayManager'
]
