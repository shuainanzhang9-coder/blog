from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = 'auth.login'
    login_manager.login_message = '请先登录'
    login_manager.login_message_category = 'warning'

    from app.views.blog import blog_bp
    from app.views.auth import auth_bp
    from app.views.admin import admin_bp

    app.register_blueprint(blog_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    # 注册模板过滤器
    import markdown as md

    @app.template_filter('markdown')
    def markdown_filter(text):
        return md.markdown(text, extensions=['fenced_code', 'tables', 'codehilite'])

    @app.template_filter('truncate_html')
    def truncate_html_filter(text, length=200):
        import re
        clean = re.compile('<.*?>')
        plain = re.sub(clean, '', text)
        return plain[:length] + '...' if len(plain) > length else plain

    return app
