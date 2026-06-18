"""
模板存储模块
管理提问模板的持久化存储
"""

import json
import os
from typing import List, Optional, Dict
from dataclasses import dataclass, asdict


@dataclass
class PromptTemplate:
    """提问模板数据模型"""
    
    id: str = ""
    name: str = ""
    template: str = ""
    is_default: bool = False
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'PromptTemplate':
        """从字典创建模板"""
        return cls(**data)


class TemplateStorage:
    """模板存储管理器"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化模板存储管理器
        
        Args:
            data_dir: 数据文件目录
        """
        self.data_dir = data_dir
        self.data_file = os.path.join(data_dir, "templates.json")
        self._ensure_data_dir()
        self._ensure_data_file()
    
    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _ensure_data_file(self):
        """确保数据文件存在，如果不存在则创建默认模板"""
        if not os.path.exists(self.data_file):
            default_templates = self._get_default_templates()
            self._save_data([t.to_dict() for t in default_templates])
    
    def _get_default_templates(self) -> List[PromptTemplate]:
        """
        获取默认模板列表
        
        Returns:
            默认模板列表
        """
        return [
            PromptTemplate(
                id="default_1",
                name="基础完善",
                template="这段提示词，有什么不足，专业术语或其他语言描述，帮我完善他",
                is_default=True
            ),
            PromptTemplate(
                id="default_2",
                name="优缺点分析",
                template="请分析这段提示词的优缺点，并提供改进建议",
                is_default=True
            ),
            PromptTemplate(
                id="default_3",
                name="优化建议",
                template="这段提示词在哪些方面可以优化？请提供具体建议",
                is_default=True
            ),
            PromptTemplate(
                id="default_4",
                name="专业重写",
                template="请用更专业的术语重写这段提示词",
                is_default=True
            ),
            PromptTemplate(
                id="default_5",
                name="逻辑优化",
                template="这段提示词的逻辑是否清晰？如何改进？",
                is_default=True
            ),
            PromptTemplate(
                id="default_6",
                name="指令明确化",
                template="这段提示词的指令是否明确？如何使指令更清晰？",
                is_default=True
            )
        ]
    
    def _load_data(self) -> List[dict]:
        """
        加载数据文件
        
        Returns:
            数据字典列表
        """
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def _save_data(self, data: List[dict]):
        """
        保存数据到文件
        
        Args:
            data: 数据字典列表
        """
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_all_templates(self) -> List[PromptTemplate]:
        """
        获取所有模板
        
        Returns:
            模板列表
        """
        data = self._load_data()
        return [PromptTemplate.from_dict(template) for template in data]
    
    def get_template_by_id(self, template_id: str) -> Optional[PromptTemplate]:
        """
        根据ID获取模板
        
        Args:
            template_id: 模板ID
            
        Returns:
            模板对象，如果不存在返回None
        """
        templates = self.get_all_templates()
        for template in templates:
            if template.id == template_id:
                return template
        return None
    
    def add_template(self, name: str, template_text: str) -> PromptTemplate:
        """
        添加新模板
        
        Args:
            name: 模板名称
            template_text: 模板内容
            
        Returns:
            新创建的模板对象
        """
        import uuid
        
        templates = self.get_all_templates()
        
        new_template = PromptTemplate(
            id=str(uuid.uuid4()),
            name=name,
            template=template_text,
            is_default=False
        )
        
        templates.append(new_template)
        self._save_data([t.to_dict() for t in templates])
        
        return new_template
    
    def update_template(self, template_id: str, name: str = None, template_text: str = None) -> bool:
        """
        更新模板
        
        Args:
            template_id: 模板ID
            name: 新的模板名称（可选）
            template_text: 新的模板内容（可选）
            
        Returns:
            是否更新成功
        """
        templates = self.get_all_templates()
        
        for i, template in enumerate(templates):
            if template.id == template_id:
                if name is not None:
                    templates[i].name = name
                if template_text is not None:
                    templates[i].template = template_text
                self._save_data([t.to_dict() for t in templates])
                return True
        
        return False
    
    def delete_template(self, template_id: str) -> bool:
        """
        删除模板
        
        Args:
            template_id: 模板ID
            
        Returns:
            是否删除成功
        """
        templates = self.get_all_templates()
        
        # 不允许删除默认模板
        for template in templates:
            if template.id == template_id and template.is_default:
                return False
        
        templates = [t for t in templates if t.id != template_id]
        self._save_data([t.to_dict() for t in templates])
        
        return True
    
    def reset_to_defaults(self) -> bool:
        """
        重置为默认模板
        
        Returns:
            是否重置成功
        """
        try:
            default_templates = self._get_default_templates()
            self._save_data([t.to_dict() for t in default_templates])
            return True
        except Exception as e:
            print(f"重置模板失败: {e}")
            return False
    
    def get_template_count(self) -> int:
        """
        获取模板总数
        
        Returns:
            模板数量
        """
        return len(self.get_all_templates())
    
    def search_templates(self, keyword: str) -> List[PromptTemplate]:
        """
        搜索模板
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            匹配的模板列表
        """
        templates = self.get_all_templates()
        keyword_lower = keyword.lower()
        
        results = []
        for template in templates:
            if (keyword_lower in template.name.lower() or
                keyword_lower in template.template.lower()):
                results.append(template)
        
        return results
    
    def export_templates(self, export_file: str) -> bool:
        """
        导出模板
        
        Args:
            export_file: 导出文件路径
            
        Returns:
            是否导出成功
        """
        try:
            templates = self.get_all_templates()
            with open(export_file, 'w', encoding='utf-8') as f:
                json.dump([t.to_dict() for t in templates], f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"导出模板失败: {e}")
            return False
    
    def import_templates(self, import_file: str) -> bool:
        """
        导入模板
        
        Args:
            import_file: 导入文件路径
            
        Returns:
            是否导入成功
        """
        try:
            with open(import_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if not isinstance(data, list):
                return False
            
            # 验证数据格式
            for item in data:
                if not all(key in item for key in ['id', 'name', 'template']):
                    return False
            
            # 合并模板（保留现有模板，添加新模板）
            existing_templates = self.get_all_templates()
            existing_ids = {t.id for t in existing_templates}
            
            new_templates = []
            for item in data:
                if item['id'] not in existing_ids:
                    new_templates.append(PromptTemplate.from_dict(item))
            
            all_templates = existing_templates + new_templates
            self._save_data([t.to_dict() for t in all_templates])
            
            return True
        except Exception as e:
            print(f"导入模板失败: {e}")
            return False
