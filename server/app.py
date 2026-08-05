from config import *
from models import *
from schema import *

'''Authentication and Authorization routes'''
class Signup(Resource):
    def post(self):

        request_json = request.get_json()

        username = request_json.get('username')
        password = request_json.get('password')

        user = User(
            username=username
        )
        user.password_hash = password

        try:
            db.session.add(user)
            db.session.commit()
            access_token = create_access_token(identity=str(user.id))
            return make_response(jsonify(token=access_token, user=User_Schema().dump(user)), 200)
        except IntegrityError:
            return {'error': '422 Unprocessable Entity'}, 422

class Login(Resource):
    def post(self):

        username = request.json['username']
        password = request.json['password']

        user = User.query.filter(User.username == username).first()

        if user and user.authenticate(password):
            access_token = create_access_token(identity=str(user.id))
            return make_response(jsonify(token=access_token, user=User_Schema().dump(user)), 200)

        return {'errors': ['401 Unauthorized']}, 401

class CheckUser(Resource):
    def get(self):
        user_id = get_jwt_identity()
            
        user = User.query.filter(User.id == user_id).first()
        
        return User_Schema().dump(user), 200

@app.before_request
def check_if_logged_in():
    open_access_list = [
        'signup',
        'login',
        'check_user'
    ]

    if (request.endpoint) not in open_access_list and (not verify_jwt_in_request()):
        return {'error': '401 Unauthorized'}, 401
    
'''Routes for performing CRUD operations on the notes resource'''
class Notes(Resource):
    def get(self):
        notes = Note.query.all()
        if notes:
            note_schema = Note_Schema(many=True,exclude=('user',))
            return note_schema.dump(notes)
        else:
            return {"error":"No notes to show"}

    def post(self):
        data = request.get_json()
        new_note = Note(title=data['title'],content=data['content'],date_created=data['date_created'],user_id=get_jwt_identity())

        try:
            db.session.add(new_note)
            db.session.commit()
            return Note_Schema().dump(new_note), 201

        except IntegrityError:
            return {'error': '422 Unprocessable Entity'}, 422

class Single_Note(Resource):
    def patch(self,id):
        data = request.get_json()
        note = Note.query.filter(Note.id == id).first()

        if note.user_id == get_jwt_identity():
            note.title = data['title']
            note.content = data['content']
            db.session.commit()
            return {'message': f'{data['title']} has been updated'}, 200
        else:
            return {'error': '403 Forbidden'}, 403

    def delete(self,id):
        note = Note.query.filter(Note.id == id).first()

        if note.user_id == get_jwt_identity():
            db.session.delete(note)
            db.session.commit()
            return {'message': 'note has been deleted succesfully'}, 200
        else:
            return {'error': '403 Forbidden'}, 403

api.add_resource(Signup, '/signup', endpoint='signup')
api.add_resource(Login, '/login', endpoint='login')
api.add_resource(CheckUser, '/me', endpoint='me')
api.add_resource(Notes, '/notes', endpoint='note')
api.add_resource(Single_Note, '/notes/<id>', endpoint='single_note')

if __name__ == '__main__':
    app.run(debug=True,port=5555)


