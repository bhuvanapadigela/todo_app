from flask import render_template, request, redirect, url_for
from models.task import db, Task

def init_routes(app):

    @app.route('/')
    def index():
        tasks = Task.query.all()
        return render_template('index.html', tasks=tasks)

    @app.route('/add', methods=['POST'])
    def add_task():
        title = request.form.get('title')

        if title:
            new_task = Task(title=title)
            db.session.add(new_task)
            db.session.commit()

        return redirect(url_for('index'))

    @app.route('/update/<int:id>')
    def update_task(id):
        task = Task.query.get_or_404(id)
        task.completed = not task.completed
        db.session.commit()

        return redirect(url_for('index'))

    @app.route('/delete/<int:id>')
    def delete_task(id):
        task = Task.query.get_or_404(id)

        db.session.delete(task)
        db.session.commit()

        return redirect(url_for('index'))

    @app.route('/edit/<int:id>', methods=['GET', 'POST'])
    def edit_task(id):
        task = Task.query.get_or_404(id)

        if request.method == 'POST':
            task.title = request.form['title']
            db.session.commit()

            return redirect(url_for('index'))

        return render_template('edit_task.html', task=task)