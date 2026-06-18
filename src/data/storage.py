"""
数据存储模块
负责JSON文件的读写操作
"""

import json
import os
from typing import List, Optional
from .models import PromptRecord


class Storage:
    """数据存储管理器"""
    
    def __init__(self, data_dir: str = "data"):
        """
        初始化存储管理器
        
        Args:
            data_dir: 数据文件目录
        """
        self.data_dir = data_dir
        self.data_file = os.path.join(data_dir, "records.json")
        self._ensure_data_dir()
        self._ensure_data_file()
    
    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _ensure_data_file(self):
        """确保数据文件存在"""
        if not os.path.exists(self.data_file):
            self._save_data([])
    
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
    
    def get_all_records(self) -> List[PromptRecord]:
        """
        获取所有记录
        
        Returns:
            记录列表
        """
        data = self._load_data()
        return [PromptRecord.from_dict(record) for record in data]
    
    def get_record_by_id(self, record_id: str) -> Optional[PromptRecord]:
        """
        根据ID获取记录
        
        Args:
            record_id: 记录ID
            
        Returns:
            记录对象，如果不存在返回None
        """
        records = self.get_all_records()
        for record in records:
            if record.id == record_id:
                return record
        return None
    
    def save_record(self, record: PromptRecord) -> bool:
        """
        保存记录
        
        Args:
            record: 记录对象
            
        Returns:
            是否保存成功
        """
        try:
            records = self.get_all_records()
            
            # 检查是否已存在，存在则更新
            for i, existing_record in enumerate(records):
                if existing_record.id == record.id:
                    records[i] = record
                    self._save_data([r.to_dict() for r in records])
                    return True
            
            # 不存在则添加
            records.append(record)
            self._save_data([r.to_dict() for r in records])
            return True
        except Exception as e:
            print(f"保存记录失败: {e}")
            return False
    
    def delete_record(self, record_id: str) -> bool:
        """
        删除记录
        
        Args:
            record_id: 记录ID
            
        Returns:
            是否删除成功
        """
        try:
            records = self.get_all_records()
            records = [r for r in records if r.id != record_id]
            self._save_data([r.to_dict() for r in records])
            return True
        except Exception as e:
            print(f"删除记录失败: {e}")
            return False
    
    def search_records(self, keyword: str) -> List[PromptRecord]:
        """
        搜索记录
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            匹配的记录列表
        """
        records = self.get_all_records()
        keyword_lower = keyword.lower()
        
        results = []
        for record in records:
            if (keyword_lower in record.original_prompt.lower() or
                keyword_lower in record.improved_result.lower() or
                keyword_lower in record.reflection.lower()):
                results.append(record)
        
        return results
    
    def get_record_count(self) -> int:
        """
        获取记录总数
        
        Returns:
            记录数量
        """
        return len(self.get_all_records())
    
    def clear_all_records(self) -> bool:
        """
        清空所有记录
        
        Returns:
            是否清空成功
        """
        try:
            self._save_data([])
            return True
        except Exception as e:
            print(f"清空记录失败: {e}")
            return False
    
    def export_records(self, export_file: str, format: str = "json") -> bool:
        """
        导出记录
        
        Args:
            export_file: 导出文件路径
            format: 导出格式 (json, csv, markdown)
            
        Returns:
            是否导出成功
        """
        try:
            records = self.get_all_records()
            
            if format == "json":
                with open(export_file, 'w', encoding='utf-8') as f:
                    json.dump([r.to_dict() for r in records], f, ensure_ascii=False, indent=2)
            
            elif format == "csv":
                import csv
                with open(export_file, 'w', encoding='utf-8', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(['ID', '原始提示词', '改进结果', '反思', '创建时间', '更新时间'])
                    for record in records:
                        writer.writerow([
                            record.id,
                            record.original_prompt,
                            record.improved_result,
                            record.reflection,
                            record.created_at,
                            record.updated_at
                        ])
            
            elif format == "markdown":
                with open(export_file, 'w', encoding='utf-8') as f:
                    f.write("# 提示词记录导出\n\n")
                    for i, record in enumerate(records, 1):
                        f.write(f"## 记录 {i}\n\n")
                        f.write(f"**原始提示词:**\n{record.original_prompt}\n\n")
                        f.write(f"**改进结果:**\n{record.improved_result}\n\n")
                        f.write(f"**反思:**\n{record.reflection}\n\n")
                        f.write(f"**创建时间:** {record.created_at}\n\n")
                        f.write("---\n\n")
            
            return True
        except Exception as e:
            print(f"导出记录失败: {e}")
            return False
