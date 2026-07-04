from flask import Flask
from models.task import db
from routes.task_routes import init_routes

app = Flask(__name__)

app.config.from_pyfile('instance/config.py')

db.init_app(app)

with app.app_context():
    db.create_all()

init_routes(app)

if __name__ == '__main__':
    app.run(debug=True)