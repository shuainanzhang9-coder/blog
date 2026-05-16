"""
初始化数据库并创建示例数据
运行: python init_db.py
"""
from app import create_app, db
from app.models import User, Post, Category, Tag, Comment
from slugify import slugify

app = create_app()

with app.app_context():
    # 删除所有表并重新创建
    db.drop_all()
    db.create_all()

    # 创建管理员用户
    admin = User(
        username='admin',
        email='admin@example.com',
        bio='这是博客管理员，热爱技术与生活。',
        is_admin=True
    )
    admin.set_password('admin123')
    db.session.add(admin)

    # 创建普通用户
    user1 = User(username='alice', email='alice@example.com')
    user1.set_password('alice123')
    db.session.add(user1)

    # 创建分类
    cat1 = Category(name='技术', slug='tech', description='技术文章，编程学习')
    cat2 = Category(name='生活', slug='life', description='生活随笔，日常记录')
    cat3 = Category(name='读书', slug='reading', description='读书笔记，书评')
    db.session.add_all([cat1, cat2, cat3])

    # 创建标签
    tags_data = ['Python', 'Flask', 'Web开发', '前端', '生活随笔', '读书', 'Linux', 'Docker']
    tags = []
    for t in tags_data:
        tag = Tag(name=t, slug=slugify(t, allow_unicode=True))
        db.session.add(tag)
        tags.append(tag)

    db.session.flush()

    # 创建示例文章
    posts_data = [
        {
            'title': '使用 Flask 构建个人博客系统',
            'body': '''# 使用 Flask 构建个人博客系统

Flask 是一个用 Python 编写的轻量级 Web 框架，非常适合构建中小型 Web 应用。

## 为什么选择 Flask？

1. **简洁轻量**：核心非常简洁，没有过多的强制约束
2. **灵活扩展**：通过各种扩展可以添加 ORM、表单验证、认证等功能  
3. **Pythonic**：代码风格非常 Pythonic，易于上手

## 核心组件

### Flask-SQLAlchemy

ORM 工具，让我们可以用 Python 类来定义数据库模型：

```python
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
```

### Flask-Login

用户认证管理：

```python
from flask_login import LoginManager, login_user, logout_user

login_manager = LoginManager()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
```

## 总结

Flask 是构建个人项目的绝佳选择，学习曲线平滑，文档丰富，社区活跃。
''',
            'summary': '本文介绍如何使用 Flask 框架搭建一个功能完整的个人博客系统，涵盖用户认证、文章管理、评论等核心功能。',
            'category': cat1,
            'tags': [tags[0], tags[1], tags[2]],
        },
        {
            'title': 'Python 装饰器完全指南',
            'body': '''# Python 装饰器完全指南

装饰器是 Python 中一个强大且优雅的特性，本文将深入讲解装饰器的原理和实际应用。

## 什么是装饰器？

装饰器本质上是一个**函数**，它接受另一个函数作为参数，并返回一个新函数。

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("函数执行前")
        result = func(*args, **kwargs)
        print("函数执行后")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("World")
# 输出:
# 函数执行前
# Hello, World!
# 函数执行后
```

## 带参数的装饰器

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hello!")
```

## 实际应用场景

- **性能计时**：测量函数执行时间
- **缓存**：`functools.lru_cache`
- **权限验证**：Flask 的 `@login_required`
- **日志记录**：自动记录函数调用
''',
            'summary': '深入讲解 Python 装饰器的原理和使用，从基础语法到实际应用场景全面覆盖。',
            'category': cat1,
            'tags': [tags[0]],
        },
        {
            'title': '周末徒步大明山记',
            'body': '''# 周末徒步大明山记

趁着好天气，和朋友们一起去大明山徒步，记录一下这次美好的旅行。

## 出发

清晨六点，我们从市区出发，驱车两小时到达山脚。空气清新，山间云雾缭绕，心情格外舒畅。

## 登山过程

山路虽然有些陡峭，但沿途的风景让人忘却了疲惫：

- 清晨的薄雾在山间飘荡
- 野花开得正盛，红的、黄的、紫的
- 偶尔能听到鸟鸣声从林间传来

## 山顶

经过近三小时的攀登，终于到达山顶。视野开阔，可以俯瞰整个山谷，云海在脚下翻涌，壮观极了。

## 感悟

城市生活节奏太快，偶尔走进大自然，让身心都得到充分的休息。建议大家有空多出去走走！

> 生活不止眼前的苟且，还有诗和远方。
''',
            'summary': '周末和朋友一起徒步大明山，分享沿途风景和感悟。',
            'category': cat2,
            'tags': [tags[4]],
        },
        {
            'title': '《深度工作》读书笔记',
            'body': '''# 《深度工作》读书笔记

卡尔·纽波特的《深度工作》提出了一个在这个浮浅时代极为重要的观念。

## 核心观点

**深度工作**（Deep Work）：在无干扰的专注状态下进行的职业活动，使个人的认知能力发挥到极致。

**浮浅工作**（Shallow Work）：对认知要求不高的事务性工作，往往在受到干扰的情况下开展。

## 为什么深度工作越来越稀缺？

1. 开放式办公室
2. 社交媒体和即时通讯
3. "总是在线"的工作文化

## 实践策略

### 选择工作哲学

- **隐居型**：完全隔离，适合作家
- **双峰型**：划定深度工作时间段
- **节奏型**：每天固定时间深度工作（**最适合大多数人**）
- **新闻记者型**：见缝插针

### 具体方法

```
每天早上 9:00 - 12:00 深度工作时间
- 关闭手机
- 关闭社交软件
- 专注一个重要任务
```

## 总结

在注意力经济时代，**专注本身就是一种稀缺资源**，谁能保持深度工作的能力，谁就能在竞争中脱颖而出。

⭐⭐⭐⭐⭐ 强烈推荐！
''',
            'summary': '卡尔·纽波特《深度工作》读书笔记，探讨在注意力分散时代如何保持专注、创造高价值成果。',
            'category': cat3,
            'tags': [tags[5]],
        },
        {
            'title': 'Docker 入门到实践',
            'body': '''# Docker 入门到实践

Docker 是现代软件开发中不可或缺的容器化工具，本文带你快速上手。

## Docker 是什么？

Docker 是一个开源的容器化平台，它让开发者可以将应用及其依赖打包到一个轻量级、可移植的容器中。

## 核心概念

| 概念 | 说明 |
|------|------|
| Image（镜像） | 容器的模板，只读 |
| Container（容器） | 镜像的运行实例 |
| Dockerfile | 构建镜像的脚本 |
| Registry | 镜像仓库（如 Docker Hub）|

## 快速开始

### 安装 Docker

```bash
# Ubuntu
curl -fsSL https://get.docker.com | sh

# 验证安装
docker --version
```

### 运行第一个容器

```bash
docker run hello-world
docker run -d -p 80:80 nginx
```

### 编写 Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "run.py"]
```

## Docker Compose

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "5000:5000"
  db:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
```

## 总结

Docker 极大简化了部署流程，"一次构建，到处运行"让开发与生产环境保持一致。
''',
            'summary': 'Docker 从入门到实践，涵盖核心概念、常用命令、Dockerfile 编写和 Docker Compose 使用。',
            'category': cat1,
            'tags': [tags[6], tags[7]],
        },
    ]

    created_posts = []
    for i, pd in enumerate(posts_data):
        slug = slugify(pd['title'], allow_unicode=True)
        post = Post(
            title=pd['title'],
            slug=slug,
            body=pd['body'],
            summary=pd['summary'],
            is_published=True,
            author_id=admin.id,
            category_id=pd['category'].id,
            views=(i + 1) * 37
        )
        post.tags = pd['tags']
        db.session.add(post)
        created_posts.append(post)

    db.session.flush()

    # 创建示例评论
    comments_data = [
        (created_posts[0], admin, '写得非常好，对我帮助很大！', None),
        (created_posts[0], user1, '感谢分享，Flask 真的很适合入门。', None),
        (created_posts[1], user1, '装饰器这块讲解得很清晰，赞！', None),
        (created_posts[2], user1, '好羡慕，想去徒步！', None),
        (created_posts[3], admin, '深度工作确实值得每个知识工作者读一读。', None),
    ]

    for post, author, body, parent_id in comments_data:
        comment = Comment(
            body=body,
            author_id=author.id,
            post_id=post.id,
            parent_id=parent_id,
            is_approved=True
        )
        db.session.add(comment)

    db.session.commit()

    print("✅ 数据库初始化完成！")
    print("\n📋 账号信息：")
    print("  管理员: admin / admin123")
    print("  普通用户: alice / alice123")
    print("\n🌐 访问地址: http://localhost:5000")
    print("⚙️  管理后台: http://localhost:5000/admin")
