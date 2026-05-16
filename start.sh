#!/bin/bash
# 博客系统一键启动脚本

set -e

echo "🚀 正在启动 Flask 个人博客系统..."

cd "$(dirname "$0")"

# 安装依赖
echo "📦 安装依赖..."
pip install -r requirements.txt -q

# 初始化数据库（仅首次）
if [ ! -f "instance/blog.db" ]; then
    echo "🗄️  初始化数据库..."
    mkdir -p instance
    python init_db.py
else
    echo "✅ 数据库已存在，跳过初始化"
fi

# 启动服务
echo "🌐 启动服务: http://localhost:5000"
echo "⚙️  管理后台: http://localhost:5000/admin"
echo "🔑 管理员账号: admin / admin123"
echo ""
python run.py
