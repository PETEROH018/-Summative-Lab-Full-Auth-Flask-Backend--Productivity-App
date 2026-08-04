from flask import Flask,request,session,make_response,jsonify
from sqlalchemy.orm import selectinload
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from flask_restful import Api,Resource
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager,create_access_token,get_jwt_identity,verify_jwt_in_request
from sqlalchemy.exc import IntegrityError

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "i-should-be-secret-and-stored-in-env-variables"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

db = SQLAlchemy()
migrate = Migrate(app, db)
db.init_app(app)

bcrypt = Bcrypt(app)

jwt = JWTManager(app)

api = Api(app)