@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo   提示词优化记录工具 - 打包脚本
echo ========================================
echo.

:: 检查Python是否可用
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

:: 安装依赖
echo [1/3] 正在安装依赖...
pip install pystray Pillow pyinstaller --quiet
if %errorlevel% neq 0 (
    echo [警告] 依赖安装可能不完整，继续尝试打包...
)

:: 打包
echo [2/3] 正在打包为可执行文件...
pyinstaller --onefile --windowed --name "提示词优化工具" --icon=NONE main.py

if %errorlevel% neq 0 (
    echo [错误] 打包失败！
    pause
    exit /b 1
)

:: 完成
echo [3/3] 打包完成！
echo.
echo 可执行文件位置: dist\提示词优化工具.exe
echo.
echo ========================================
pause
