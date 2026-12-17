from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.admin import Admin

class AdminSchema(SQLAlchemySchema):
	class Meta:
		model = Admin
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	username = auto_field(
		error_messages={
			"required": "username est requis.",
			"null": "username ne doit pas être null.",
			"validator_failed": "echec de la validation",
		}
	)
	email = auto_field(
		validate=[
			validate.Email(error="email n'est pas valide")
		],
		error_messages={
			"required": "email est requis.",
			"null": "email ne doit pas être null.",
			"validator_failed": "echec de la validation",
		}
	)
	password = auto_field(
		load_only=True,
		validate=[
			validate.Length(
				min=6, 
				max=225, 
				error="password doit au moins avoir 6 charactères"
			)
		],
		error_messages={
			"required": "password est requis.",
			"null": "password ne doit pas être null.",
			"validator_failed": "echec de la validation",
		}
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
