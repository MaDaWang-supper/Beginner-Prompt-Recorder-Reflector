# 提示词优化记录工具

<div align="center">

**一个专为AI提示词优化设计的桌面应用程序**

帮助你记录、反思和优化AI提示词，提升提示词质量

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)]()

</div>

---

## 功能特点

### 核心功能

- **提示词记录** - 记录原始提示词和改进后的结果
- **反思功能** - 手动填写反思内容，总结优化经验
- **提问模板** - 内置多套提问模板，一键复制发给AI助手
- **模板管理** - 自定义添加、编辑、删除提问模板

### 便捷功能

- **系统托盘** - 最小化到系统托盘，不占用任务栏
- **开机自启动** - 支持Windows开机自启动
- **数据导出** - 支持导出为JSON、CSV、Markdown格式
- **快捷键** - 支持Ctrl+N/S/P/R等快捷操作
- **搜索功能** - 实时搜索历史记录

### 界面设计

- **极简现代风格** - 清爽的浅色主题，专业的视觉体验
- **卡片式布局** - 内容分区清晰，操作直观
- **响应式设计** - 自适应窗口大小

---

## 快速开始

### 方式一：直接运行（需要Python环境）

1. **克隆项目**
   ```bash
   git clone https://github.com/yourusername/prompt-optimizer.git
   cd prompt-optimizer
   ```

2. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **运行程序**
   ```bash
   python main.py
   ```

### 方式二：使用启动脚本（推荐）

1. 下载项目
2. 双击 `run.bat` 即可运行

### 方式三：打包为可执行文件

1. 下载项目
2. 双击 `build.bat`
3. 在 `dist` 文件夹中找到生成的 `.exe` 文件

---

## 项目结构

```
prompt-optimizer/
├── main.py                 # 主程序入口
├── run.bat                 # 快速启动脚本
├── build.bat               # 打包脚本
├── setup.py                # 安装配置
├── requirements.txt        # 依赖列表
├── LICENSE                 # MIT许可证
├── .gitignore              # Git忽略文件
├── README.md               # 项目说明
│
├── src/                    # 源代码
│   ├── __init__.py
│   ├── ui/                 # 用户界面
│   │   ├── __init__.py
│   │   ├── main_window.py  # 主窗口
│   │   └── styles.py       # 现代风格样式
│   ├── data/               # 数据管理
│   │   ├── __init__.py
│   │   ├── models.py       # 数据模型
│   │   ├── storage.py      # 记录存储
│   │   └── template_storage.py  # 模板存储
│   └── utils/              # 工具函数
│       ├── __init__.py
│       ├── helpers.py      # 辅助函数
│       ├── autostart.py    # 开机自启动
│       └── tray.py         # 系统托盘
│
├── data/                   # 数据目录（运行时生成）
│   ├── records.json        # 记录数据
│   └── templates.json      # 模板数据
│
└── docs/                   # 文档
    ├── design.md           # 设计文档
    └── user_guide.md       # 用户指南
```

---

## 使用说明

### 基本操作

| 操作 | 方法 |
|------|------|
| 新建记录 | 点击"新建"按钮 或 `Ctrl+N` |
| 保存记录 | 点击"保存记录" 或 `Ctrl+S` |
| 复制提示词 | 点击"复制提示词" 或 `Ctrl+P` |
| 复制结果 | 点击"复制结果" 或 `Ctrl+R` |
| 搜索记录 | 在搜索框输入关键词 |

### 提问模板

软件内置6套提问模板：

1. **基础完善** - "这段提示词，有什么不足，专业术语或其他语言描述，帮我完善他"
2. **优缺点分析** - "请分析这段提示词的优缺点，并提供改进建议"
3. **优化建议** - "这段提示词在哪些方面可以优化？请提供具体建议"
4. **专业重写** - "请用更专业的术语重写这段提示词"
5. **逻辑优化** - "这段提示词的逻辑是否清晰？如何改进？"
6. **指令明确化** - "这段提示词的指令是否明确？如何使指令更清晰？"

### 模板管理

- 在"模板管理"标签页中添加自定义模板
- 双击模板可快速编辑
- 默认模板不可删除，但可编辑内容

### 系统托盘

- 关闭窗口时自动最小化到系统托盘
- 双击托盘图标恢复窗口
- 右键托盘图标显示菜单

### 开机自启动

- 在"设置"标签页中启用/禁用
- 或通过菜单"设置 → 开机自启动"

---

## 技术栈

- **Python 3.8+** - 主要编程语言
- **Tkinter** - GUI框架（Python内置）
- **pystray** - 系统托盘支持
- **Pillow** - 图像处理
- **JSON** - 数据存储

---

## 开发相关

### 环境准备

```bash
# 克隆项目
git clone https://github.com/yourusername/prompt-optimizer.git
cd prompt-optimizer

# 创建虚拟环境（可选）
python -m venv venv
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 运行测试

```bash
python main.py
```

### 打包发布

```bash
# 使用打包脚本
build.bat

# 或手动打包
pip install pyinstaller
pyinstaller --onefile --windowed --name "提示词优化工具" main.py
```

---

## 更新日志

### v1.3.0 (2026-06-18)
- 新增极简现代风格界面
- 优化卡片式布局设计
- 改进搜索框占位符效果

### v1.2.0 (2026-06-18)
- 新增模板管理功能
- 支持添加、编辑、删除自定义模板
- 模板数据持久化存储

### v1.1.0 (2026-06-18)
- 新增系统托盘支持
- 新增开机自启动功能
- 优化窗口关闭行为

### v1.0.0 (2026-06-18)
- 初始版本发布
- 实现基本的提示词记录功能
- 实现反思记录功能
- 实现提问模板功能

---

## 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开一个Pull Request

---

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 联系方式

- **GitHub**: [yourusername](https://github.com/yourusername)
- **Email**: your.email@example.com

---

## 致谢

感谢所有为这个项目做出贡献的人！

---

<div align="center">

**如果这个项目对你有帮助，请给一个 Star ⭐**

</div>
