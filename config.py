import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'blog.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    POSTS_PER_PAGE = 10
    BLOG_TITLE = '我的个人博客'
    BLOG_SUBTITLE = '记录生活，分享技术'
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME') or 'admin'
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'app', 'static', 'images')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
