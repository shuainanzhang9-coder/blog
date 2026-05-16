from flask import Blueprint, render_template, request, current_app, abort
from app.models import Post, Category, Tag, Comment
from app import db
from app.forms import CommentForm, SearchForm
from flask_login import login_required, current_user
from sqlalchemy import or_

blog_bp = Blueprint('blog', __name__)


@blog_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 10)
    pagination = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc())\
        .paginate(page=page, per_page=per_page)
    posts = pagination.items
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/index.html',
                           posts=posts,
                           pagination=pagination,
                           categories=categories,
                           tags=tags,
                           recent_posts=recent_posts)


@blog_bp.route('/post/<slug>')
def post_detail(slug):
    post = Post.query.filter_by(slug=slug, is_published=True).first_or_404()
    post.views += 1
    db.session.commit()
    form = CommentForm()
    comments = Comment.query.filter_by(post_id=post.id, is_approved=True, parent_id=None)\
        .order_by(Comment.created_at.asc()).all()
    prev_post = Post.query.filter(
        Post.id < post.id, Post.is_published == True
    ).order_by(Post.id.desc()).first()
    next_post = Post.query.filter(
        Post.id > post.id, Post.is_published == True
    ).order_by(Post.id.asc()).first()
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/post_detail.html',
                           post=post,
                           form=form,
                           comments=comments,
                           prev_post=prev_post,
                           next_post=next_post,
                           categories=categories,
                           tags=tags,
                           recent_posts=recent_posts)


@blog_bp.route('/post/<slug>/comment', methods=['POST'])
@login_required
def add_comment(slug):
    from flask import redirect, url_for, flash
    post = Post.query.filter_by(slug=slug, is_published=True).first_or_404()
    form = CommentForm()
    parent_id = request.form.get('parent_id', type=int)
    if form.validate_on_submit():
        comment = Comment(
            body=form.body.data,
            author_id=current_user.id,
            post_id=post.id,
            parent_id=parent_id
        )
        db.session.add(comment)
        db.session.commit()
        flash('评论发表成功！', 'success')
    return redirect(url_for('blog.post_detail', slug=slug))


@blog_bp.route('/category/<slug>')
def category(slug):
    cat = Category.query.filter_by(slug=slug).first_or_404()
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 10)
    pagination = Post.query.filter_by(category_id=cat.id, is_published=True)\
        .order_by(Post.created_at.desc())\
        .paginate(page=page, per_page=per_page)
    posts = pagination.items
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/category.html',
                           cat=cat, posts=posts, pagination=pagination,
                           categories=categories, tags=tags, recent_posts=recent_posts)


@blog_bp.route('/tag/<slug>')
def tag(slug):
    tag = Tag.query.filter_by(slug=slug).first_or_404()
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 10)
    posts_query = Post.query.filter(
        Post.tags.any(Tag.slug == slug), Post.is_published == True
    ).order_by(Post.created_at.desc())
    pagination = posts_query.paginate(page=page, per_page=per_page)
    posts = pagination.items
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/tag.html',
                           tag=tag, posts=posts, pagination=pagination,
                           categories=categories, tags=tags, recent_posts=recent_posts)


@blog_bp.route('/search')
def search():
    q = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config.get('POSTS_PER_PAGE', 10)
    if q:
        pagination = Post.query.filter(
            Post.is_published == True,
            or_(Post.title.contains(q), Post.body.contains(q))
        ).order_by(Post.created_at.desc()).paginate(page=page, per_page=per_page)
    else:
        pagination = Post.query.filter_by(is_published=False).paginate(page=1, per_page=per_page)
    posts = pagination.items
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/search.html',
                           posts=posts, pagination=pagination, q=q,
                           categories=categories, tags=tags, recent_posts=recent_posts)


@blog_bp.route('/about')
def about():
    categories = Category.query.all()
    tags = Tag.query.all()
    recent_posts = Post.query.filter_by(is_published=True)\
        .order_by(Post.created_at.desc()).limit(5).all()
    return render_template('blog/about.html',
                           categories=categories, tags=tags, recent_posts=recent_posts)
