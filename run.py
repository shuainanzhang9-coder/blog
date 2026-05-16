from app import create_app, db
from app.models import User, Post, Category, Tag, Comment

app = create_app()


@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Post': Post,
            'Category': Category, 'Tag': Tag, 'Comment': Comment}


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
