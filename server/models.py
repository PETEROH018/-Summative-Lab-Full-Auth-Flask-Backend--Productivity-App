from config import *
from sqlalchemy.ext.hybrid import hybrid_property

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String,nullable=False)
    _password_hash = db.Column(db.String,nullable=False)

    notes = db.relationship('Note', back_populates='user', cascade= 'all, delete-orphan')


    @hybrid_property # This property ensures that the password hash stored in the database cannot be viewed through a query
    def password_hash(self):
        raise AttributeError('Password hashes cannot be viewed.')

    @password_hash.setter # This setter is used to salt and hash a password using bcrypt before it is stored in the database
    def password_hash(self, password):
        password_hash = bcrypt.generate_password_hash(
            password.encode('utf-8'))
        self._password_hash = password_hash.decode('utf-8')

    # This method handles comparing the hash of the password provided by a user during login with the hash stored in the database
    def authenticate(self, password): 
        return bcrypt.check_password_hash(
            self._password_hash, password.encode('utf-8'))

class Note(db.Model):
    __tablename__ = 'notes'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(20), nullable=False)
    content = db.Column(db.String(150), nullable=False)
    date_created = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer(), db.ForeignKey('users.id'), nullable=False)

    user = db.relationship('User', back_populates='notes')