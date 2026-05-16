@echo off
chcp 65001 > nul
echo 🚀 正在启动 Flask 个人博客系统...

cd /d "%~dp0"

echo 📦 安装依赖...
pip install -r requirements.txt -q

if not exist "instance\blog.db" (
    echo 🗄️  初始化数据库...
    if not exist "instance" mkdir instance
    python init_db.py
) else (
    echo ✅ 数据库已存在，跳过初始化
)

echo.
echo 🌐 访问地址: http://localhost:5000
echo ⚙️  管理后台: http://localhost:5000/admin
echo 🔑 管理员账号: admin / admin123
echo.

python run.py
pause
