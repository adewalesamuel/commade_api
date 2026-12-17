from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field

from ..schemas.slot import SlotSchema
from ..models.booking import Booking

class BookingSchema(SQLAlchemySchema):
	class Meta:
		model = Booking
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	full_name = auto_field(
		error_messages={
			"required": "full_name est requis.",
			"null": "full_name ne doit pas être null.",
			"validator_failed": "echec de la validation.",
		}
	)
	email = auto_field(
		validate=[
			validate.Email(error="email n'est pas valide"), 
			validate.Length(max=225)
		], 
		error_messages={
			"required": "full_name est requis.",
			"null": "full_name ne doit pas être null.",
			"validator_failed": "echec de la validation.",
		}
	)
	slot_id = auto_field(
		error_messages={
			"required": "slot_id est requis.",
			"null": "slot_id ne doit pas être null.",
			"validator_failed": "echec de la validation.",
		}
	)
	slot = fields.Nested(SlotSchema)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
