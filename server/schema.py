from marshmallow import fields,validate,ValidationError
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from models import *

class User_Schema(SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        sqla_session = db.session

    notes = fields.Nested("Note_Schema", many=True, exclude=('user',))

class Note_Schema(SQLAlchemyAutoSchema):
    class Meta:
        model = Note
        load_instance = True
        sqla_session = db.session

    user = fields.Nested("User_Schema", exclude=('notes',))