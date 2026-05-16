from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from functools import wraps
from app.models import Post, Category, Tag, Comment, User
from app.forms import PostForm, CategoryForm, TagForm
from app import db
import os, uuid
from flask import current_app
from slugify import slugify

admin_bp = Blueprint('admin', __name__)


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated


@admin_bp.route('/')
@login_required
@admin_required
def index():
    post_count = Post.query.count()
    comment_count = Comment.query.count()
    user_count = User.query.count()
    category_count = Category.query.count()
    recent_posts = Post.query.order_by(Post.created_at.desc()).limit(5).all()
    recent_comments = Comment.query.order_by(Comment.created_at.desc()).limit(5).all()
    return render_template('admin/index.html',
                           post_count=post_count,
                           comment_count=comment_count,
                           user_count=user_count,
                           category_count=category_count,
                           recent_posts=recent_posts,
                           recent_comments=recent_comments)


# ---- 文章管理 ----
@admin_bp.route('/posts')
@login_required
@admin_required
def posts():
    page = request.args.get('page', 1, type=int)
    pagination = Post.query.order_by(Post.created_at.desc()).paginate(page=page, per_page=15)
    return render_template('admin/posts.html', posts=pagination.items, pagination=pagination)


@admin_bp.route('/post/new', methods=['GET', 'POST'])
@login_required
@admin_required
def new_post():
    form = PostForm()
    form.category_id.choices = [(0, '-- 无分类 --')] + [
        (c.id, c.name) for c in Category.query.order_by('name').all()
    ]
    if form.validate_on_submit():
        slug = slugify(form.title.data, allow_unicode=True)
        # 确保 slug 唯一
        base_slug = slug
        counter = 1
        while Post.query.filter_by(slug=slug).first():
            slug = f"{base_slug}-{counter}"
            counter += 1
        post = Post(
            title=form.title.data,
            slug=slug,
            body=form.body.data,
            summary=form.summary.data,
            is_published=form.is_published.data,
            author_id=current_user.id,
            category_id=form.category_id.data if form.category_id.data != 0 else None
        )
        # 处理标签
        if form.tags.data:
            tag_names = [t.strip() for t in form.tags.data.split(',') if t.strip()]
            for tag_name in tag_names:
                tag_slug = slugify(tag_name, allow_unicode=True)
                tag = Tag.query.filter_by(slug=tag_slug).first()
                if not tag:
                    tag = Tag(name=tag_name, slug=tag_slug)
                    db.session.add(tag)
                post.tags.append(tag)
        # 处理封面图
        if form.cover_image.data:
            upload_folder = current_app.config['UPLOAD_FOLDER']
            os.makedirs(upload_folder, exist_ok=True)
            ext = form.cover_image.data.filename.rsplit('.', 1)[1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"
            form.cover_image.data.save(os.path.join(upload_folder, filename))
            post.cover_image = filename
        db.session.add(post)
        db.session.commit()
        flash('文章发布成功！', 'success')
        return redirect(url_for('admin.posts'))
    return render_template('admin/post_form.html', form=form, title='新建文章')


@admin_bp.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm(obj=post)
    form.category_id.choices = [(0, '-- 无分类 --')] + [
        (c.id, c.name) for c in Category.query.order_by('name').all()
    ]
    if request.method == 'GET':
        form.tags.data = ', '.join([t.name for t in post.tags])
        form.category_id.data = post.category_id or 0
    if form.validate_on_submit():
        post.title = form.title.data
        post.body = form.body.data
        post.summary = form.summary.data
        post.is_published = form.is_published.data
        post.category_id = form.category_id.data if form.category_id.data != 0 else None
        # 更新标签
        post.tags.clear()
        if form.tags.data:
            tag_names = [t.strip() for t in form.tags.data.split(',') if t.strip()]
            for tag_name in tag_names:
                tag_slug = slugify(tag_name, allow_unicode=True)
                tag = Tag.query.filter_by(slug=tag_slug).first()
                if not tag:
                    tag = Tag(name=tag_name, slug=tag_slug)
                    db.session.add(tag)
                post.tags.append(tag)
        # 处理封面图
        if form.cover_image.data:
            upload_folder = current_app.config['UPLOAD_FOLDER']
            os.makedirs(upload_folder, exist_ok=True)
            ext = form.cover_image.data.filename.rsplit('.', 1)[1].lower()
            filename = f"{uuid.uuid4().hex}.{ext}"
            form.cover_image.data.save(os.path.join(upload_folder, filename))
            post.cover_image = filename
        db.session.commit()
        flash('文章更新成功！', 'success')
        return redirect(url_for('admin.posts'))
    return render_template('admin/post_form.html', form=form, title='编辑文章', post=post)


@admin_bp.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('文章已删除', 'success')
    return redirect(url_for('admin.posts'))


# ---- 分类管理 ----
@admin_bp.route('/categories')
@login_required
@admin_required
def categories():
    cats = Category.query.all()
    return render_template('admin/categories.html', categories=cats)


@admin_bp.route('/category/new', methods=['GET', 'POST'])
@login_required
@admin_required
def new_category():
    form = CategoryForm()
    if form.validate_on_submit():
        slug = slugify(form.name.data, allow_unicode=True)
        cat = Category(name=form.name.data, slug=slug, description=form.description.data)
        db.session.add(cat)
        db.session.commit()
        flash('分类创建成功', 'success')
        return redirect(url_for('admin.categories'))
    return render_template('admin/category_form.html', form=form, title='新建分类')


@admin_bp.route('/category/<int:cat_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_category(cat_id):
    cat = Category.query.get_or_404(cat_id)
    form = CategoryForm(obj=cat)
    if form.validate_on_submit():
        cat.name = form.name.data
        cat.slug = slugify(form.name.data, allow_unicode=True)
        cat.description = form.description.data
        db.session.commit()
        flash('分类更新成功', 'success')
        return redirect(url_for('admin.categories'))
    return render_template('admin/category_form.html', form=form, title='编辑分类', cat=cat)


@admin_bp.route('/category/<int:cat_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_category(cat_id):
    cat = Category.query.get_or_404(cat_id)
    db.session.delete(cat)
    db.session.commit()
    flash('分类已删除', 'success')
    return redirect(url_for('admin.categories'))


# ---- 评论管理 ----
@admin_bp.route('/comments')
@login_required
@admin_required
def comments():
    page = request.args.get('page', 1, type=int)
    pagination = Comment.query.order_by(Comment.created_at.desc()).paginate(page=page, per_page=20)
    return render_template('admin/comments.html', comments=pagination.items, pagination=pagination)


@admin_bp.route('/comment/<int:comment_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    flash('评论已删除', 'success')
    return redirect(url_for('admin.comments'))


@admin_bp.route('/comment/<int:comment_id>/toggle', methods=['POST'])
@login_required
@admin_required
def toggle_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    comment.is_approved = not comment.is_approved
    db.session.commit()
    return redirect(url_for('admin.comments'))


# ---- 用户管理 ----
@admin_bp.route('/users')
@login_required
@admin_required
def users():
    all_users = User.query.all()
    return render_template('admin/users.html', users=all_users)
