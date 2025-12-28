from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from models import db, ToDo
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://user:password@db:5432/tododb')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'default_secret')
db.init_app(app)


@app.route('/')
def home():
    return jsonify({'message': 'ToDo API is running! Use /todos for CRUD operations.'})

@app.route('/todos', methods=['GET', 'POST'])
def manage_todos():
    if request.method == 'POST':
        data = request.get_json()
        new_todo = ToDo(title=data['title'], completed=False)
        db.session.add(new_todo)
        db.session.commit()
        return jsonify({'id': new_todo.id}), 201
    todos = ToDo.query.all()
    return jsonify([{'id': t.id, 'title': t.title, 'completed': t.completed} for t in todos])

@app.route('/todos/<int:id>', methods=['PUT', 'DELETE'])
def todo(id):
    todo = ToDo.query.get_or_404(id)
    if request.method == 'PUT':
        data = request.get_json()
        todo.title = data['title']
        todo.completed = data['completed']
        db.session.commit()
        return jsonify({'message': 'Updated'})
    db.session.delete(todo)
    db.session.commit()
    return jsonify({'message': 'Deleted'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
