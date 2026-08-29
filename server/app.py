from flask import request, jsonify
from flask_restful import Resource
from flask_jwt_extended import jwt_required, create_access_token, get_jwt_identity

from config import app, db, api
from models import User, Task

# --- Authentication Resources ---

class Signup(Resource):
    def post(self):
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return {'error': 'Username and password are required'}, 400

        if User.query.filter_by(username=username).first():
            return {'error': 'Username already exists'}, 400

        try:
            new_user = User(username=username)
            new_user.password_hash = password
            db.session.add(new_user)
            db.session.commit()

            # Generate JWT token immediately on registration
            access_token = create_access_token(identity=new_user.id)
            return {'user': new_user.to_dict(), 'access_token': access_token}, 201
        except Exception as e:
            return {'error': str(e)}, 422

class Login(Resource):
    def post(self):
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        user = User.query.filter_by(username=username).first()

        if user and user.authenticate(password):
            access_token = create_access_token(identity=user.id)
            return {'user': user.to_dict(), 'access_token': access_token}, 200
        
        return {'error': 'Invalid username or password'}, 401

class CheckToken(Resource):
    @jwt_required()
    def get(self):
        # Retrieve user identity directly from the valid token context
        current_user_id = get_jwt_identity()
        user = User.query.filter_by(id=current_user_id).first()
        if user:
            return user.to_dict(), 200
        return {'error': 'User not found'}, 404


# --- Protected Tasks Resources ---

class TasksResource(Resource):
    @jwt_required()
    def get(self):
        current_user_id = get_jwt_identity()
        
        # Simple pagination implementation
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        tasks_query = Task.query.filter_by(user_id=current_user_id)
        paginated_tasks = tasks_query.paginate(page=page, per_page=per_page, error_out=False)
        
        return {
            'tasks': [task.to_dict() for task in paginated_tasks.items],
            'total': paginated_tasks.total,
            'page': paginated_tasks.page,
            'pages': paginated_tasks.pages
        }, 200

    @jwt_required()
    def post(self):
        current_user_id = get_jwt_identity()
        data = request.get_json()
        
        title = data.get('title')
        if not title:
            return {'error': 'Task title is required'}, 400

        new_task = Task(
            title=title,
            description=data.get('description'),
            completed=data.get('completed', False),
            user_id=current_user_id
        )
        
        db.session.add(new_task)
        db.session.commit()
        return new_task.to_dict(), 201

class TaskByIdResource(Resource):
    @jwt_required()
    def patch(self, id):
        current_user_id = get_jwt_identity()
        task = Task.query.filter_by(id=id, user_id=current_user_id).first()
        
        if not task:
            return {'error': 'Task not found or unauthorized'}, 404
            
        data = request.get_json()
        
        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'completed' in data:
            task.completed = data['completed']
            
        db.session.commit()
        return task.to_dict(), 200

    @jwt_required()
    def delete(self, id):
        current_user_id = get_jwt_identity()
        task = Task.query.filter_by(id=id, user_id=current_user_id).first()
        
        if not task:
            return {'error': 'Task not found or unauthorized'}, 404
            
        db.session.delete(task)
        db.session.commit()
        return {}, 204

# Register routing paths to our Resources
api.add_resource(Signup, '/signup')
api.add_resource(Login, '/login')
api.add_resource(CheckToken, '/check_token')
api.add_resource(TasksResource, '/tasks')
api.add_resource(TaskByIdResource, '/tasks/<int:id>')

if __name__ == '__main__':
    app.run(port=5555, debug=True)