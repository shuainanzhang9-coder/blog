from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, BooleanField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError, Optional
from app.models import User


class LoginForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(message='请输入用户名')])
    password = PasswordField('密码', validators=[DataRequired(message='请输入密码')])
    remember_me = BooleanField('记住我')
    submit = SubmitField('登录')


class RegisterForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(3, 20, message='用户名长度3-20字符')])
    email = StringField('邮箱', validators=[DataRequired(), Email(message='邮箱格式不正确')])
    password = PasswordField('密码', validators=[DataRequired(), Length(6, 128, message='密码长度至少6位')])
    password2 = PasswordField('确认密码', validators=[DataRequired(), EqualTo('password', message='两次密码不一致')])
    submit = SubmitField('注册')

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('用户名已存在')

    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('邮箱已注册')


class ProfileForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    bio = TextAreaField('个人简介', validators=[Optional(), Length(max=500)])
    avatar = FileField('头像', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'gif'], '只允许图片文件')])
    submit = SubmitField('保存')


class PostForm(FlaskForm):
    title = StringField('标题', validators=[DataRequired(), Length(1, 200)])
    body = TextAreaField('内容', validators=[DataRequired()])
    summary = TextAreaField('摘要', validators=[Optional(), Length(max=500)])
    category_id = SelectField('分类', coerce=int, validators=[Optional()])
    tags = StringField('标签（逗号分隔）', validators=[Optional()])
    cover_image = FileField('封面图片', validators=[FileAllowed(['jpg', 'jpeg', 'png'], '只允许图片')])
    is_published = BooleanField('立即发布', default=True)
    submit = SubmitField('保存')


class CommentForm(FlaskForm):
    body = TextAreaField('评论内容', validators=[DataRequired(), Length(1, 1000)])
    submit = SubmitField('发表评论')


class CategoryForm(FlaskForm):
    name = StringField('分类名称', validators=[DataRequired(), Length(1, 50)])
    description = TextAreaField('描述', validators=[Optional()])
    submit = SubmitField('保存')


class TagForm(FlaskForm):
    name = StringField('标签名称', validators=[DataRequired(), Length(1, 50)])
    submit = SubmitField('保存')


class SearchForm(FlaskForm):
    q = StringField('搜索', validators=[DataRequired()])
    submit = SubmitField('搜索')
