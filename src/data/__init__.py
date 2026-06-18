"""
数据模块
包含数据模型和存储功能
"""

from .models import PromptRecord
from .storage import Storage
from .template_storage import PromptTemplate, TemplateStorage

__all__ = ['PromptRecord', 'Storage', 'PromptTemplate', 'TemplateStorage']
