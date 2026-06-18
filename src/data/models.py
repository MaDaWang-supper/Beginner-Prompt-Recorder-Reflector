"""
数据模型模块
定义提示词记录的数据结构
"""

import uuid
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class PromptRecord:
    """提示词记录数据模型"""
    
    id: str = None
    original_prompt: str = ""
    improved_result: str = ""
    reflection: str = ""
    created_at: str = None
    updated_at: str = None
    
    def __post_init__(self):
        """初始化后处理"""
        if self.id is None:
            self.id = str(uuid.uuid4())
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        if self.updated_at is None:
            self.updated_at = self.created_at
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'PromptRecord':
        """从字典创建记录"""
        return cls(**data)
    
    def update(self, **kwargs):
        """更新记录"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        self.updated_at = datetime.now().isoformat()
    
    def is_empty(self) -> bool:
        """检查记录是否为空"""
        return not (self.original_prompt or self.improved_result or self.reflection)
    
    def get_summary(self, max_length: int = 50) -> str:
        """获取记录摘要"""
        text = self.original_prompt or self.improved_result or self.reflection
        if len(text) <= max_length:
            return text
        return text[:max_length] + "..."
